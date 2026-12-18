"""Correct Me12 diagnostic setup, preserving R2 and the native exception path."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210'
original=(N/'guest-system-r2/system_probe.c').read_text()
assert hashlib.sha256((N/'guest-system-r2/system_probe.c').read_bytes()).hexdigest()==json.loads((N/'guest-system-r2/build.json').read_text())['source_SHA256']
s=original
changes=[
 ('const char *names[3]={"notepad.exe","calc.exe","mspaint.exe"};',
  'const char *names[3]={"C:\\\\WINDOWS\\\\NOTEPAD.EXE","C:\\\\CALC.EXE","C:\\\\MSPAINT.EXE"};'),
 ('char cmd[32];','char cmd[80];'),
 ('static LONG WINAPI fault_filter(EXCEPTION_POINTERS*x){',
  'static volatile DWORD ro_target;\nstatic LONG WINAPI fault_filter(EXCEPTION_POINTERS*x){'),
 ('DWORD r[20]={0x10e5fa17,1};','DWORD r[20]={0x10e5fa17,2};'),
 ('r[15]=x->ContextRecord->SegCs;',
  'r[15]=x->ContextRecord->SegCs;r[16]=ro_target;r[17]=0x726f6361;'),
 ('if(!cas)ExitProcess(0xdead1003);LONG got=cas(p,2,0);',
  'if(!cas)ExitProcess(0xdead1003);ro_target=(DWORD)p;LONG got=cas(p,2,0);'),
 ('BOOL expected=ok&&w==WAIT_OBJECT_0&&code==EXCEPTION_ACCESS_VIOLATION&&n==sizeof(r)&&r[0]==0x10e5fa17&&r[7]==EXCEPTION_ACCESS_VIOLATION&&identity_ok;',
  'BOOL expected=ok&&w==WAIT_OBJECT_0&&(code==EXCEPTION_ACCESS_VIOLATION||code==0xffffffff)&&n==sizeof(r)&&r[0]==0x10e5fa17&&r[1]==2&&r[6]==pi.dwProcessId&&r[7]==EXCEPTION_ACCESS_VIOLATION&&r[8]==r[12]&&r[9]==2&&r[10]==1&&r[11]!=0&&r[11]==r[16]&&(r[15]&3)==3&&r[17]==0x726f6361&&identity_ok;')]
for old,new in changes:
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
source=S/'source/system_probe_r3.c';source.open('x',encoding='utf-8',newline='\n').write(s)
builder=(N/'source/build_system_probe.py').read_text()
for old,new in [
 ("N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent",'N=Path('+repr(str(N))+');E=N.parent;P=E.parent;D=P.parent'),
 ("out=N/'guest-system-r1'",'out=Path('+repr(str(S/'guest-system-r3'))+')'),
 ("(N/'source/system_probe.c')",'Path('+repr(str(source))+')')]:
 assert builder.count(old)==1;builder=builder.replace(old,new)
exec(compile(builder,'qualified-actual-provider-builder-R3-setup-correction','exec'),dict(__file__=__file__,__name__='system_probe_R3'))
p=S/'guest-system-r3/build.json';r=json.loads(p.read_text());r.update(parent=str(N/'guest-system-r2/build.json'),
 reasons=['Accessory files absent, not CPU crashes','Native Me AV child terminates with FFFFFFFF; retain strong fresh fault witness'],
 changes=[dict(original=a,replacement=b) for a,b in changes],
 preserves_native_unhandled_exception_termination=True,
 requires_RO_fault_UID_PID_write_target_EIP_CS_version=True,
 Windows_modules_modified=False)
p.write_text(json.dumps(r,indent=2))
