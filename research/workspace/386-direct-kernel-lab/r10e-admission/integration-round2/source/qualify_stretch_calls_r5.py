"""Finite native application-init profile. Elapsed emulator time is not exclusive CPU cost."""
from pathlib import Path
import sys, ast, struct, collections
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
R=E/'integration-round2';case=E/'windows/me-apps-9'
filename=sys.argv[1]
assert filename.startswith('API-')and filename.endswith('.json')and '/'not in filename and '\\'not in filename
snapshot=read('windows/me-apps-9/'+filename)
assert snapshot['UID']=='28ffbfc002255206c5ab3a71abba01c7'
source=(R/'source/qualify_iid_calls.py').read_text(encoding='utf-8')
fn=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef)and n.name=='fingerprint')
ns={'struct':struct};exec(compile(ast.Module(body=[fn],type_ignores=[]),'same-byte-fingerprint-contract','exec'),ns)
fingerprint=ns['fingerprint']
f=fat_view(E/'windows/me-apps-7')
try:raw=f.read('WINDOWS/SYSTEM/GDI32.DLL')
finally:f.close()
provider=pefile.PE(data=raw);base=provider.OPTIONAL_HEADER.ImageBase
rva=next(s.address for s in provider.DIRECTORY_ENTRY_EXPORT.symbols if s.name==b'StretchBlt')
game_path=P.parent/'StreetChaves_1.5A/Chaves.exe'
assert sha(game_path)=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
game=pefile.PE(str(game_path));rows=[];groups={}
signed=lambda x:x-(1<<32)if x&0x80000000 else x
for row in snapshot['records']:
 if row['id']!=5:continue
 entry=fingerprint(provider,base+rva,base,row['before'])
 after=fingerprint(game,row['retpc'],game.OPTIONAL_HEADER.ImageBase,row['after'])if row['returned']else None
 qualified=bool(row['returned']and not row['unreadable']and entry['pass']and after['pass']and row['return_event']>row['entry_event'])
 data={'index':row['index'],'caller_PC':hex(row['retpc']),'FS_base':hex(row['fs_base']),'CR3':hex(row['cr3']),
       'entry_event':row['entry_event'],'return_event':row['return_event'],'entry_ms':row['entry_ms'],'return_ms':row['return_ms'],
       'returned':bool(row['returned']),'BOOL_result':row['retval']if row['returned']else None,
       'first10_arguments':row['args'],'dest_width':signed(row['args'][3]),'dest_height':signed(row['args'][4]),
       'source_width':signed(row['args'][8]),'source_height':signed(row['args'][9]),
       'provider_fingerprint':entry,'caller_fingerprint':after,'qualified_return':qualified}
 rows.append(data)
 if qualified:
  key=(row['fs_base'],row['cr3'],row['esp'],row['retpc'],row['return_event'],tuple(row['args']))
  groups.setdefault(key,[]).append(data)
latencies=[max(x['return_ms']for x in group)-min(x['entry_ms']for x in group)for group in groups.values()]
out={'UTC':now(),'UID':snapshot['UID'],'snapshot':filename,'API_metadata':snapshot['metadata'],
 'StretchBlt_entry_attempts':len(rows),'qualified_return_observation_groups':len(groups),
 'qualified_BOOL_true_groups':sum(bool(group[0]['BOOL_result'])for group in groups.values()),
 'qualified_BOOL_false_groups':sum(not group[0]['BOOL_result']for group in groups.values()),
 'pending_entry_attempts':sum(not row['returned']for row in rows),
 'negative_source_width_groups':sum(group[0]['source_width']<0 for group in groups.values()),
 'observed_elapsed_emulator_ms':{'minimum':min(latencies)if latencies else None,'maximum':max(latencies)if latencies else None,'sum':sum(latencies)},
 'rows':rows,'provider_SHA256':hashlib.sha256(raw).hexdigest(),'fingerprint_function_source_SHA256':hashlib.sha256(ast.get_source_segment(source,fn).encode()).hexdigest(),
 'scope':['Cx486DLC40 original-game graphical initialization, not Am386 performance or gameplay',
          'Watch armed before phase7 game release; entries require live byte qualification',
          'Only first10of11arguments captured; ROP is not captured at entry',
          'Groups combine exact same-context same-return-event attempts, not a universal logical invocation reconstruction',
          'Elapsed emulated time includes scheduling and I/O; not exclusive CPU cycles or FPS',
          'No new optimization candidates or Windows code modifications']}
target='integration-round2/Me9-StretchBlt-'+Path(filename).stem+'.json'
assert not(E/target).exists();write(target,out)
print({k:out[k]for k in ['StretchBlt_entry_attempts','qualified_return_observation_groups','qualified_BOOL_true_groups','qualified_BOOL_false_groups','pending_entry_attempts','negative_source_width_groups','observed_elapsed_emulator_ms']})
