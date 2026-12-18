"""Compare current closed Me11 DOS CPU-flag path with historical verified patch.
Historical boot is not substituted for a new Me11 runtime observation.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent
sys.path[:0]=[str(P/'r10b-sign-hybrid-audit/source'),str(E/'source')]
from vm_support import fat_class
from resources import require
require('Me11-readonly-CPU-loader-identity',1_000_000)
f=fat_class()(E/'windows/me-apps-11/disk.img')
try:raw=f.read('WINDOWS/SYSTEM/VMM32.VXD')
finally:f.close()
pinned=json.loads((N/'Me11-live-NMI-byte-contract.json').read_text());assert hashlib.sha256(raw).hexdigest()==pinned['installed_VMM32_SHA256']
history=D/'386-cpu-identification-audit/me/ac-detection-patch';build=json.loads((history/'patch-build-and-tests.json').read_text());boot=json.loads((history/'boot-verification.json').read_text());reference=(history/'VMM32-ac-detection.VXD').read_bytes();assert hashlib.sha256(reference).hexdigest()==build['patched_sha256']
assert boot['GetWinFlags_after']=='0x1825' and boot['WF_CPU386'] and not boot['WF_CPU486']
site=int(build['replaced_instruction_offset'],16);stub=int(build['stub_file_offset'],16);stub_bytes=bytes.fromhex(build['stub_bytes']);replacement=bytes.fromhex(build['replacement_bytes'])
h1=struct.unpack_from('<I',reference,60)[0];h2=struct.unpack_from('<I',raw,60)[0];length=min(h1,h2)
rows=[]
for label,a,b in [('CPU_detection_site',site,site+len(replacement)),('AC_stub',stub,stub+len(stub_bytes)),('entire_common_DOS_prefix',0,length)]:
 x=reference[a:b];y=raw[a:b];rows.append({'label':label,'file_range':[hex(a),hex(b)],'bytes':b-a,'reference_SHA256':hashlib.sha256(x).hexdigest(),'Me11_SHA256':hashlib.sha256(y).hexdigest(),'equal':x==y,'first_differences':[hex(a+i) for i,(u,v) in enumerate(zip(x,y)) if u!=v][:24]})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'Me11_VMM32_SHA256':pinned['installed_VMM32_SHA256'],'historical_reference':str(history/'VMM32-ac-detection.VXD'),'historical_reference_SHA256':build['patched_sha256'],
 'historical_boot_report':str(history/'boot-verification.json'),'historical_boot_report_SHA256':hashlib.sha256((history/'boot-verification.json').read_bytes()).hexdigest(),
 'historical_GetWinFlags':boot['GetWinFlags_after'],'secondary_header_offsets':[hex(h1),hex(h2)],'comparisons':rows,
 'historical_interpretation':'1825h includes WF_CPU386(4), so unchanged KERNEL32 initializer would retain its slow dispatch pointers in that observed boot.',
 'current_runtime_dispatch_not_yet_observed':True,'candidate_policy':'Do not assign savings or prioritize a new AC selector until current early initializer/dispatch counters show a native-entry fallback JMP is actually executed.',
 'references':['https://bitsavers.trailing-edge.com/pdf/microsoft/windows_3.0/Windows_Programmers_Reference_1990.pdf#page=401','https://sources.debian.org/src/wine/8.0~repack-4/include/wine/winbase16.h'],
 'Windows_disk_or_ISO_modified':False,'selector_admitted':False}
p=N/'Me11-CPU-loader-historical-path-identity.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'regions':[{'label':r['label'],'equal':r['equal']} for r in rows],'historical_WinFlags':'0x1825','current_runtime_not_inferred':True}))
