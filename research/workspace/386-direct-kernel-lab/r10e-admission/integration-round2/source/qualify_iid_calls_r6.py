"""Qualify real IID bytes, provider and distinct caller fingerprints; keep retries."""
from pathlib import Path
import sys, struct, re, ast
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0, str(P.parent/'xp486-cpuid/tools/python'))
import pefile

tag, filename = sys.argv[1:3]
assert tag == 'me-apps-10' and re.fullmatch(r'[A-Za-z0-9_.-]+\.json', filename)
prep = read(f'windows/{tag}/preparation.json')
snapshot = read(f'windows/{tag}/'+filename)
assert snapshot['UID'] == prep['run_id']
helper_path = Path(prep['benchmark_host_copy'])
assert sha(helper_path) == prep['benchmark_sha256']
game_path = P.parent/'StreetChaves_1.5A/Chaves.exe'
assert sha(game_path) == 'bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
caller_raw = {'helper': helper_path.read_bytes(), 'game': game_path.read_bytes()}
callers = {name: pefile.PE(data=raw) for name, raw in caller_raw.items()}
fat = fat_view(E/'windows/me-apps-7')
try:
    provider_raw = {name: fat.read('WINDOWS/SYSTEM/'+name+'.DLL') for name in ['DDRAW','DSOUND']}
finally: fat.close()
providers = {name: pefile.PE(data=raw) for name, raw in provider_raw.items()}
addresses = dict((row[0], row[1]) for row in read(f'windows/{tag}/API-targets.json')['targets'])
draw_rva = next(s.address for s in providers['DDRAW'].DIRECTORY_ENTRY_EXPORT.symbols if s.name==b'DirectDrawCreate')
sound_rva = next(s.address for s in providers['DSOUND'].DIRECTORY_ENTRY_EXPORT.symbols if s.name==b'DirectSoundCreate')
bases = {'DDRAW': addresses[1]-draw_rva, 'DSOUND': addresses[2]-sound_rva}

def fingerprint(pe, address, base, words):
    rva = address-base
    count = min(32, (4096-(address&4095))//4*4)
    if rva < 0 or rva+count > pe.OPTIONAL_HEADER.SizeOfImage:
        return {'pass':False,'reason':'Outside image'}
    live = struct.pack('<8I', *words[51:59])[:count]
    disk = pe.get_data(rva,count)
    ignored = set()
    for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
        for item in block.entries:
            if not item.type: continue
            width = {1:2,2:2,3:4}.get(item.type)
            if width is None: return {'pass':False,'reason':'Unsupported relocation type','type':item.type}
            ignored.update(k-rva for k in range(item.rva,item.rva+width) if rva<=k<rva+count)
    mismatches = [k for k in range(count) if k not in ignored and (k>=len(disk) or live[k]!=disk[k])]
    executable = any(s.Characteristics&0x20000000 and s.VirtualAddress<=rva< s.VirtualAddress+s.Misc_VirtualSize for s in pe.sections)
    return {'pass':not mismatches and count-len(ignored)>=16 and executable,
            'RVA':hex(rva),'nonfixup_bytes':count-len(ignored),'mismatches':mismatches,'executable_section':executable}

from fingerprint_memo import wrap
fingerprint = wrap(fingerprint, next(n for n in ast.parse(Path(__file__).read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='fingerprint'))

expected = bytes.fromhex('9a50599cbd39d1118c4a00c04fd930c5')
rows=[]
for record in snapshot['records']:
    if record['id'] not in [1,2,4]: continue
    module = 'DSOUND' if record['id']==2 else 'DDRAW'
    before = fingerprint(providers[module],addresses[record['id']],bases[module],record['before'])
    matches = {name:fingerprint(pe,record['retpc'],pe.OPTIONAL_HEADER.ImageBase,record['after'])
               for name,pe in callers.items()} if record['returned'] else {}
    owners = [name for name,match in matches.items() if match['pass']]
    iid = struct.pack('<4I',*record['iid_dwords']) if record.get('iid_valid_mask')==15 else None
    ordered = bool(record.get('entry_event',0) and record.get('return_event',0)>record['entry_event'] and record.get('return_ms',0)>=record.get('entry_ms',0))
    good = bool(record['returned'] and not record['unreadable'] and before['pass'] and len(owners)==1 and ordered)
    rows.append({'index':record['index'],'id':record['id'],'returned':bool(record['returned']),
                 'HRESULT':hex(record['retval'])if record['returned']else None,'outvalue':hex(record['outvalue']),
                 'provider':module,'provider_entry':before,'caller_fingerprints':matches,'unique_caller':owners[0]if len(owners)==1 else None,
                 'IID_hex':iid.hex()if iid else None,'actual_IDirectDraw4_IID':record['id']==4 and iid==expected,
                 'entry_event':record.get('entry_event'),'return_event':record.get('return_event'),
                 'entry_ms':record.get('entry_ms'),'return_ms':record.get('return_ms'),'event_order_valid':ordered,
                 'CR3':hex(record['cr3']),'FS_base':hex(record['fs_base']),'return_PC':hex(record['retpc']),
                 'qualified_return':good,'S_OK_nonnull':good and record['retval']==0 and record['outvalue']!=0})
helper_positive = any(r['unique_caller']=='helper' and r['actual_IDirectDraw4_IID'] and r['S_OK_nonnull'] for r in rows)
game_positive = any(r['unique_caller']=='game' and r['actual_IDirectDraw4_IID'] and r['S_OK_nonnull'] for r in rows)
output={'UTC':now(),'UID':snapshot['UID'],'snapshot':filename,'rows':rows,'metadata':snapshot['metadata'],
        'helper_actual_IID_positive_control':helper_positive,'game_actual_IID_call_observed':game_positive,
        'game_call_is_not_menu_or_gameplay_evidence':True,'duplicate_retry_attempts_retained':True,
        'caller_fingerprint_scope':'Preferred PE base and at least16 nonfixup code bytes; require unique match among the two known callers. Not a general process/module loader proof.',
        'providers_from_byte_exact_closed_checkpoint':'windows/me-apps-7/disk-checkpoint.json',
        'provider_SHA256':{name:hashlib.sha256(raw).hexdigest()for name,raw in provider_raw.items()},
        'caller_SHA256':{name:hashlib.sha256(raw).hexdigest()for name,raw in caller_raw.items()},
        'CPU':'Am386DX40 trial','Windows_performance_claim':False}
destination='integration-round2/Me10-qualified-'+Path(filename).stem+'.json'
assert not(E/destination).exists()
write(destination,output)
print('Actual IID positive control:',helper_positive,'actual game call:',game_positive,'rows:',len(rows))
