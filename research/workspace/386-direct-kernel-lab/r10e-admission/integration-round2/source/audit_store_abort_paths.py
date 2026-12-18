"""Pin the actual linked object and archive only four short function disassemblies."""
from pathlib import Path
import sys,subprocess
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
meta=read('integration-round2/emulator-app-bind/build.json');obj=P/'r10b-sign-hybrid-audit/emulator-trace/386.obj';expected=next(r['sha256']for r in meta['link_inputs']if Path(r['path'])==obj);assert sha(obj)==expected
dump=P.parent/'86box-ezra-local/deps/ucrt64/bin/objdump.exe';root=P.parent/'86box-eisa-master-local/source/src/cpu';out=E/'integration-round2/store-abort-audit';out.mkdir(exist_ok=True);rows=[]
for name,helper in [('opMOV_w_r_a32','writememwl_2386'),('opSTOSW_a32','writememwl_2386'),('opMOV_l_r_a32','writememll_2386'),('opSTOSL_a32','writememll_2386')]:
 r=subprocess.run([str(dump),'-drw','--disassemble='+name,str(obj)],capture_output=True,text=True,check=True);s=r.stdout;assert '<'+name+'>:'in s and helper in s
 archive=out/(name+'.asm.zlib');archive.write_bytes(zlib.compress(s.encode(),9));assert zlib.decompress(archive.read_bytes())==s.encode()
 relevant=[line for line in s.splitlines()if any(x in line for x in ['writemem','x86gpf','x86np','x86ss'])]
 rows.append({'function':name,'linked_object_sha256':expected,'helper':helper,'relocation_lines':relevant,'archive':str(archive),'archive_sha256':sha(archive),'uncompressed_bytes':len(s.encode())})
headers=[{'path':str(root/name),'sha256':sha(root/name),'mtime_UTC':str((root/name).stat().st_mtime)}for name in ['386_common.h','x86_ops_mov.h','x86_ops_string.h']]
write('integration-round2/P5-P3-store-backend-evidence.json',{'UTC':now(),'linked_CPU_object_sha256':expected,'functions':rows,'current_header_fingerprints':headers,'source_review':{'386_CORE':'OPS_286_386 is defined in the pinned trace source','P5_width':2,'P3_width':4,'effective_operand':'MOV ES:[EDI],AX/EAX and STOS ES:EDI use the same address/value and width under the existing DF0 contract','segment_checks':'Both paths use SEG_CHECK_WRITE for ES and CHECK_WRITE_COMMON over [EDI,EDI+width-1]','data_write':'Both compiled pairs reference the same2386 write backend','abort':'STOS checks cpu_state.abrt before changing EDI; original MOV performs no EDI update before returning an abort. Final source/compiled ordering still needs review, not assumed from symbol equality.'},'closed_subobligation':'Actual linked code shares the width-specific memory backend, not merely similar mnemonic semantics.','not_closed':['Instruction-fetch fault chronology when4-byte MOV becomes1/2-byte STOS','Every banked/MMIO partial-write effect and exception observer','Actual Windows recovery and template publication/lifetime','Full transformation admission'],'no_new_optimization_sites':True,'Windows_integration':False})
print('Pinned compiled backend evidence saved for four functions; no admission inferred.')
