from lab import *
import sys,os
src=(BASE/'source/windows_profile.py').read_text(encoding='utf-8');(O/'source/windows_profile.py').write_text(src,encoding='utf-8')
label='dlc-cirrus-control'if os.environ.get('R10B_NATIVE_CONTROL')else'386-cirrus'
if os.environ.get('R10B_FORCED_DRIVER'):label='dlc-cirrus-forced'if os.environ.get('R10B_NATIVE_CONTROL')else'386-cirrus-forced-r2'
if os.environ.get('R10B_SETUPAPI'):label='386-cirrus-setupapi'
wrapper=(BASE/'source/windows_profile_r7.py').read_text(encoding='utf-8');wrapper=wrapper.replace("(system+'-386-r7')","(system+'-"+label+"')")
extra="""src=src.replace('for phase in range(1,7):','for phase in range(1,9):')
src=src.replace("and struct.unpack_from('<I',data,28)[0]!=0","and struct.unpack_from('<I',data,28)[0]!=0 and 1<=struct.unpack_from('<I',data,12)[0]<=9")
src=src.replace('for n in range(240):','for n in range(480):',1)
src=src.replace("'system':system,'cpu'", "'display_caps':dict(zip(['bits_per_pixel','width','height'],struct.unpack_from('<3I',data,32))),'system':system,'cpu'")
"""
wrapper=wrapper.replace("exec(compile(src,'windows-profile-branch-r7'",extra+"exec(compile(src,'R10b-Cirrus-applications'")
wrapper=wrapper.replace("exec(compile(src,'R10b-Cirrus-applications'", "src=src.replace(\"assert struct.unpack_from('<I',data,12)[0]==1,'Windows graphics initialization did not finish';\",\"assert struct.unpack_from('<I',data,12)[0]==1,'Windows graphics initialization did not finish';(case/'display-caps.json').write_text(json.dumps(dict(zip(['bits_per_pixel','width','height'],struct.unpack_from('<3I',data,32)))));\")\nexec(compile(src,'R10b-Cirrus-applications'")
if os.environ.get('R10B_NATIVE_CONTROL'):
 wrapper=wrapper.replace("exec(compile(src,'R10b-Cirrus-applications'", "src=src.replace(\"'cpu':'Am386 DX-40'\",\"'cpu':'Cx486DLC functional control'\")\nexec(compile(src,'R10b-Cirrus-applications'")
if os.environ.get('R10B_SETUPAPI'):
 injection="""src=src.replace('from vm_support import P,O,vm_module,memory','from vm_support import P,O,vm_module,memory,fat_class')
src=src.replace("client.command('step 1000')", "client.command('step 1000')\\n   if n%10==0:\\n    disk=fat_class()(case/'disk.img');log=disk.read('R10INST.LOG');disk.close()\\n    if log and len(log)>=8:\\n     stage,winerror=struct.unpack_from('<2I',log);(case/'installer-status.json').write_text(json.dumps({'stage':stage,'GetLastError':winerror,'raw_log':log.hex()}))\\n     if stage!=999:raise RuntimeError('SetupAPI stage '+str(stage)+' error '+str(winerror))",1)
src=src.replace("['bits_per_pixel','width','height'],struct.unpack_from('<3I',data,32)","['bits_per_plane','width','height','planes'],struct.unpack_from('<4I',data,32)")
"""
 wrapper=wrapper.replace("exec(compile(src,'R10b-Cirrus-applications'",injection+"exec(compile(src,'R10b-Cirrus-applications'")
exec(compile(wrapper,'private-Cirrus-controller','exec'),dict(__name__='__main__',__file__=str(O/'source/profile_graphics.py')))
