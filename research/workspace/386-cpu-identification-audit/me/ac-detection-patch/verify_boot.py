from pathlib import Path
import json,struct,hashlib
from fat_file import DISK,locate
out=Path(__file__).resolve().parent;root=out.parents[2]
capture=json.loads((out/'winflags-after.json').read_text());assert len(capture)==1
c=capture[0];assert c['cpu386'] and not c['cpu486'] and not c['cpuid_flag']
api=json.loads((out/'api-after.json').read_text());assert api[0]['dwProcessorType']==386
ram=(root/'winme-386-audit/reports/install-386-v2/boot-failure/cpu-family-after-ac70-kernel/ram.bin').read_bytes()
pd=int(c['page_directory'],16)
def read(va):
    de=struct.unpack_from('<I',ram,pd+(va>>22)*4)[0];assert de&1
    te=struct.unpack_from('<I',ram,(de&~4095)+((va>>12)&1023)*4)[0];assert te&1
    return struct.unpack_from('<I',ram,(te&~4095)+(va&4095))[0]
internal=read(0xc0263050);assert not internal&0x10000;assert not internal&0x100000
with DISK.open('rb') as f:
    vmm,_,_=locate(f)
    kernel,_,_=locate(f,('WINDOWS','SYSTEM','KERNEL32.DLL'))
assert vmm==(out/'VMM32-ac-detection.VXD').read_bytes()
assert kernel==(root/'386-cpu-identification-audit/me/installed/WINDOWS/SYSTEM/KERNEL32.DLL').read_bytes()
(out/'KERNEL32-verified.DLL').write_bytes(kernel)
report={'date':'2026-10-06','guest_pid':28180,'cpu':'AMD Am386DX 40 MHz, 387 FPU, 32 MB','boot_attempts':1,'desktop_observed':True,'GetWinFlags_before':'0x1829','GetWinFlags_after':c['winflags'],'WF_CPU386':True,'WF_CPU486':False,'CPUID_flag':False,'VMM_internal_flags_va':'0xc0263050','VMM_internal_flags_value':hex(internal),'VMM_486_flag_clear':True,'VMM_CPUID_flag_clear':True,'GetSystemInfo_actual_binary_evaluation':api[0],'GetSystemInfo_evaluation_scope':'Actual installed KERNEL32 code executed in Unicorn; only Win16 GetWinFlags thunk stubbed with flags read from guest RAM. Not a new API call inside guest.','installed_KERNEL32_matches_tested_binary':True,'installed_VMM32_matches_patch':True,'VMM32_sha256':hashlib.sha256(vmm).hexdigest(),'System_Properties_registry_label_changed':False,'DXDIAG_screen_verified':False,'DXDIAG_expected_family':'80386, possibly Intel default vendor on no-CPUID path'}
(out/'boot-verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
for language in ('ES','EN'):
    p=out/('Implementation-'+language+'.txt')
    appendix=('\nRESULTADO VERIFICADO\nMe arrancó hasta el escritorio en el primer intento. La lectura de RAM del\nPID 28180 mostró GetWinFlags=0x1825: CPU386 activado, CPU486 y CPUID\ndesactivados. La marca interna 486 de VMM también quedó desactivada.\nGetSystemInfo del KERNEL32 instalado se evaluó en Unicorn con esas banderas\nreales: dwProcessorType=386, sin CPUID. No es una llamada nueva dentro del\ninvitado. La pantalla de DXDIAG y Propiedades del sistema no se verificó.\n' if language=='ES' else '\nVERIFIED RESULT\nMe reached the desktop on the first attempt. RAM from PID 28180 showed\nGetWinFlags=0x1825: CPU386 set, CPU486 and CPUID clear. The internal VMM\n486 flag is also clear. Installed KERNEL32 GetSystemInfo was evaluated in\nUnicorn using those captured flags: dwProcessorType=386, without CPUID.\nThis is not a fresh API call inside the guest. DXDIAG and System Properties\nscreens were not verified.\n')
    text=p.read_text();assert 'VERIFIED RESULT' not in text and 'RESULTADO VERIFICADO' not in text
    p.write_text(text+appendix,encoding='utf-8')
