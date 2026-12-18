from pathlib import Path
import json,sys
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile
targets=[]
for r in json.loads((P/'r2/PE/build.json').read_text()):
 if r['file'].lower()!='wbemcomn.dll':continue
 site=next(s for s in r['sites']if bytes.fromhex(s['original_span'])==bytes.fromhex('f00fc10133c0'))
 p=pefile.PE(r['output']);address=site['entry_rva'];old=p.get_data(address,6)
 assert old[0]==0xe9 and old[-1]==0x90
 # XADD's returned EAX is immediately overwritten by XOR EAX,EAX.
 payload=bytes.fromhex('f001410033c0')
 targets.append({'source':r['output'],'aliases':[{'system':r['system'],'name':'WBEMCOMN.DLL'}],'sites':[{'safe':True,'kind':'XADD_INLINE','rva':address,'bytes':old.hex(),'replacement':payload.hex(),'original_native_bytes':site['original_span'],'fallback_body_bytes':'f0010133c0','potential_spare_bytes':1,'same_address_default_segment':'DS:ECX','atomicity':'single documented LOCK ADD memory operation','flags':'LOCK ADD and XADD set identical arithmetic flags; following XOR sets EAX to zero and preserves the established block result.','old_guard_rva':site['guard_rva'],'old_fallback_rva':site['fallback_rva'],'resume_rva':site['resume_rva']}]})
s=(T/'win9x-r6-selector.py').read_text();s=s.replace("O=P/'r6/graphics-selector'","O=P/'r6/second-pass/xadd'")
a=s.index('for f in (P/');z=s.index(" b=Path(r['source'])",a)
s=s[:a]+"for r in targets:\n sites=r['sites']\n"+s[z:]
s=s.replace("/'GLU32.DLL'","/'WBEMCOMN.DLL'")
exec(compile(s,'WBEMCOMN-load-time-inline-selector','exec'),globals())
test=(T/'win9x-r6-selector-tests.py').read_text().replace("O=R/'386-direct-kernel-lab/r6/graphics-selector'","O=R/'386-direct-kernel-lab/r6/second-pass/xadd'")
exec(compile(test,'WBEMCOMN-initializer-tests','exec'),globals())
