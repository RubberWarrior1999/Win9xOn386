from pathlib import Path
import types,json,sys,struct
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent');D=P.parent
if (O/'tools/python/z3/__init__.py').exists():
 sys.path.insert(0,str(O/'tools/python'))
 import z3  # Preload the preserved solver before old modules prepend Temp paths.
def vm_module(private=True):
 vm=types.ModuleType('win9x_private_vm');vm.__file__=str(D/'86box-eisa-master-local/vmctl.py');s=Path(vm.__file__).read_text(encoding='utf-8').replace("str(R/'roms')","str(R.parent/'winme-386-audit/emulator70/roms')")
 if private:
  exe=O/'emulator/app/86Box-win9x-profiler.exe';assert exe.exists();s=s.replace("exe=R/'app/86Box-EISA-master.exe'","exe=Path("+repr(str(exe))+")")
 exec(compile(s,vm.__file__,'exec'),vm.__dict__);return vm
def memory(client,address,length,space='linear'):
 # Deliberately do not persist broad RAM reads in automation-requests.jsonl.
 client.f.write((f'memr {address} {length} {space} 1\n').encode());client.f.flush();r=json.loads(client.f.readline());assert r.get('ok'),r;return bytes.fromhex(r['data'])
def fat_class():
 ns={'__name__':'Win9x_FAT16'};exec(compile((P/'r6/source/win9x-r6-fat.py').read_text(),'<preserved FAT16 helper>','exec'),ns);return ns['Fat16']
