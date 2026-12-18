from pathlib import Path
import sys,json,struct
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent/'ac-detection-patch'))
from fat_file import DISK,locate
with DISK.open('rb') as f:
    try:log,_,_=locate(f,('MEDIAG.BIN',))
    except AssertionError:
        print('Probe log is not present yet');sys.exit(0)
    ini,_,_=locate(f,('WINDOWS','WIN.INI'))
    reg,_,_=locate(f,('WINDOWS','SYSTEM.DAT'))
    sysdm,_,_=locate(f,('WINDOWS','SYSTEM','SYSDM.CPL'))
assert len(log)%72==0,len(log)
rows=[]
for at in range(0,len(log),72):
    raw=log[at:at+72];name=raw[:64].split(b'\0')[0].decode('cp1252');stage,value=struct.unpack_from('<II',raw,64)
    rows.append({'name':name,'stage':stage,'value':value,'hex':hex(value)})
(OUT/'MEDIAG-result.BIN').write_bytes(log);(OUT/'MEDIAG-result.json').write_text(json.dumps(rows,indent=2))
print('Probe records',len(rows),'complete',any(x['name']=='DONE' for x in rows),'startup cleared',b'run=\r\n' in ini)
for r in rows:
    if r['stage']!=100 or any(x in r['name'].upper() for x in ('HELPCTR','MSINFO','MEDIAG','RUNDLL','WINMGMT')):print(r)
regpath=OUT/'SYSTEM-after-probe.DAT';regpath.write_bytes(reg)
sys.path.insert(0,str(OUT.parents[2]/'winme-386-audit'))
from read_creg70 import parse
cpu=[{'key':k,'values':[(n,t,d.rstrip(b'\0').decode('cp1252') if t==1 else d.hex()) for n,t,d in v]} for k,v in parse(regpath) if k.lower().endswith('centralprocessor\\0')]
(OUT/'cpu-registry-after-probe.json').write_text(json.dumps(cpu,indent=2));print('CPU registry',cpu)
assert sysdm==(OUT/'SYSDM-legacy-family.CPL').read_bytes()
