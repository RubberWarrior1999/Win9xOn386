"""Regression for positive code bytes, changed code, unrelated GPRs and cache isolation."""
from pathlib import Path
import sys,ast,json,struct,hashlib,datetime
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';P=E.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile
from fingerprint_memo import wrap
src=R/'source/qualify_iid_calls.py';node=next(n for n in ast.parse(src.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='fingerprint')
exec(compile(ast.Module(body=[node],type_ignores=[]),'original-reference-qualifier','exec'))
original=fingerprint;cached=wrap(original,node)
game=P.parent/'StreetChaves_1.5A/Chaves.exe';pe=pefile.PE(str(game))
snap=json.loads((E/'windows/me-apps-9/API-final.json').read_text());rows=[r for r in snap['records'] if r['id'] in [16,18] and r['returned']][:40]
assert len(rows)==40;checks=[]
for row in rows:
 address={16:0x49ed44,18:0x443c10}[row['id']];words=list(row['before']);expected=original(pe,address,0x400000,words)
 assert expected['pass'];assert cached(pe,address,0x400000,words)==expected
 changed_regs=list(words);changed_regs[22]^=0xffffffff;changed_regs[7]^=0x100
 assert cached(pe,address,0x400000,changed_regs)==original(pe,address,0x400000,changed_regs)==expected
 changed_code=list(words);changed_code[51]^=1
 bad=original(pe,address,0x400000,changed_code);assert not bad['pass'];assert cached(pe,address,0x400000,changed_code)==bad
 poisoned=cached(pe,address,0x400000,words);poisoned['pass']=False;poisoned['mismatches'].append(999)
 assert cached(pe,address,0x400000,words)==expected
 checks.append({'record':row['index'],'positive':True,'unrelated_register_change':True,'changed_nonfixup_byte_rejected':True,'returned_dictionary_isolation':True})
for address in [0x3fffff,0x401ffb,0x400000+pe.OPTIONAL_HEADER.SizeOfImage]:
 words=[0]*64;data=pe.get_data(address-0x400000,32) if 0x400000<=address<0x400000+pe.OPTIONAL_HEADER.SizeOfImage else b''
 words[51:59]=list(struct.unpack('<8I',data.ljust(32,b'\0')[:32]))
 assert cached(pe,address,0x400000,words)==original(pe,address,0x400000,words)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'original_function_source_SHA256':hashlib.sha256(src.read_bytes()).hexdigest(),'memoizer_SHA256':hashlib.sha256((R/'source/fingerprint_memo.py').read_bytes()).hexdigest(),'real_snapshot':'windows/me-apps-9/API-final.json','rows':checks,'outside_image_and_short_page_windows_match_reference':True,'cache':cached.cache_stats,'PE_immutability_contract':True,'all_passed':True,'no_new_Windows_or_game_optimization':True,'not_a_Windows_performance_measurement':True}
(R/'fingerprint-memo-regression.json').open('x',encoding='utf-8').write(json.dumps(out,indent=2));print(json.dumps({'reference_rows':len(rows),'all_passed':True,'cache':cached.cache_stats}))
