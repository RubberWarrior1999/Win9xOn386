"""Fix only our controller's diagnostic SS:SP calculation, without any VM RPC on install."""
def context_commands(r):
 mask=0xffffffff if r['ss_ar']&0x4000 else 0xffff
 sp=r['esp']&mask;frame=((r['ebp']&mask)-64)&mask
 pc=(r['cs_base']+r['eip'])&0xffffffff
 stack=(r['ss_base']+sp)&0xffffffff;fp=(r['ss_base']+frame)&0xffffffff
 return [f'memr {pc} 128 linear 1',f'memr {stack} {min(512,mask-sp+1)} linear 1',f'memr {fp} {min(256,mask-frame+1)} linear 1','regs']

import __main__ as main
from pathlib import Path
import ast
assert main.tag=='me-apps-7'and main.uid.hex()=='90988392aad08eb76fcced52ee7b17a3'
assert Path(main.__file__).resolve().name=='run_cx486_application.py'
path=Path(main.__file__);source=path.read_text();tree=ast.parse(source);fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='service_control');code=ast.get_source_segment(source,fn)
line=next(l for l in code.splitlines()if "q['commands']=[f\"memr"in l);code=code.replace(line,"    q['commands']=context_commands(r)")
code=code.replace("'expected_unmapped_reads_not_fatal':True","'expected_unmapped_reads_not_fatal':True,'context_capture_version':2,'SS_DB_controls_SP_width':True,'frame_read_is_an_ABI_hint_not_universal_frame_proof':True")
main.context_commands=context_commands
exec(compile(code,'Me7-owned-controller-SS-SP-capture-v2','exec'),main.__dict__)
main.write(f'windows/{main.tag}/context-capture-v2-installed.json',{'UTC':main.now(),'UID':main.uid.hex(),'source':str(main.E/'integration-round2/source/capture_context_v2.py'),'source_sha256':main.sha(main.E/'integration-round2/source/capture_context_v2.py'),'existing_controller_only':True,'same_TCP':True,'no_VM_RPC_during_installation':True,'guest_CPU_OS_game_unmodified':True,'reason':'A prior USE16 context used fullESP despiteSS.DB=0; its SPread was quarantined. CorrectSPmask now used, with bounded frameprefix read.'})
