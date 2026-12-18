"""Full25byte block, genuine USE16 and both outcomes of the existing Jcc."""
from common import *
import sys,types
sys.path.insert(0,str(D/'source'))
cpu,path=sys.argv[1:3];assert path in ['taken','not-taken'];value=0x8000 if path=='taken' else 0x1000
positive='--positive' in sys.argv[3:]
base=types.ModuleType('e_block_timing');s=(D/'source/timing_v2.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");exec(compile(s,'e-block-timing','exec'),base.__dict__);sys.modules['e_block_timing']=base
s=(D/'source/common_caller_timing.py').read_text().replace('from timing_v2 import *','from e_block_timing import *').replace('timing-common-caller-r2',('timing09C3-positive-' if positive else 'timing09C3-block-')+path)
cert=read('09C3-compact-block-certificate.json');tail='66cb'+'cc'*15+'66cb';old=('eb07' if positive else '')+cert['bytes_old']+tail;new=('eb05' if positive else '')+cert['bytes_new']+tail;assert len(bytes.fromhex(old))==(46 if positive else 44)
a=s.index('PAIRS=[');b=s.index('\nTIMER=',a);pairs=[('AA_NEG_positive_entry' if positive else 'AA_NEG_block',old,old,1 if positive else 3),('NEG_positive_entry_existing_nearJcc' if positive else 'NEG_compact_existing_nearJcc',old,new,1 if positive else 3)];s=s[:a]+'PAIRS='+repr(pairs)+s[b:]
s=s.replace('mov ebx,0x1234ffff','mov ebx,0x12341000').replace('mov ebp,0x1337fffe','mov ebp,0x13372000').replace("('body',DEST,DEST+32)","('body',DEST,DEST+64)")
needle=' # Native untimed full-state controls';assert needle in s;s=s.replace(needle,f" code += ['mov word ptr [0x106e],{value}','mov word ptr [0x2068],0']\n"+needle,1)
s=s.replace("eax,esi=(0x89ab2c66,0x82c66) if 'NEG' in name else (0x89abcdef,0x80000000)",f'eax,esi=({0x89ab0000+value},{0x80000 if positive else 0x82c66})')
s=s.replace('(0x82003,esi,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,eax)','(0x82003,esi,0x13372000,0x8fffc,0x12341000,0x2468abef,0x13573000,eax)')
# Record fixture details; interrupt/debug event sequences are outside this
# Performance cost test. Neither Windows nor VRAM semantics are inferred.
s=s.replace("'model_only':True,'host_window_visible':False",f"'model_only':True,'host_window_visible':False,'Jcc_outcome':{path!r},'positive_vertical_entry':{positive!r},'full25byte_memory_block':True,'source_words':[{{'linear':0x106e,'value':{value}}},{{'linear':0x2068,'value':0}}]")
needle=" vm=types.ModuleType('vm');";assert needle in s
nv="""
 if cpu!='386':
  retained=O/'timing09C3-block-taken/dx2/nvr'
  if retained.exists() and retained.parent.resolve()!=case.resolve():
   shutil.copytree(retained,case/'nvr')
   (case/'NVR-reuse.json').write_text(json.dumps({'source':str(retained),'reason':'Same486sp3c board/RAM/floppy configuration; avoid repeating defaultCMOS BIOS setup. CPU/reset/clock remain from this profile and allPIT controls are fresh.','hashes':{str(p.relative_to(retained)):hashlib.sha256(p.read_bytes()).hexdigest() for p in retained.rglob('*') if p.is_file()}},indent=2))
"""
s=s.replace(needle,nv+'\n'+needle,1).replace("exec(compile(s,vm.__file__,'exec'),vm.__dict__);vm.launch", "exec(compile(s.replace('range(120)','range(600)'),vm.__file__,'exec'),vm.__dict__);vm.launch",1)
ns={'__name__':'e_new_block','__file__':str(O/'source/timing_compact_block.py')};exec(compile(s,'e-common-caller-full-block','exec'),ns);ns['run_common'](cpu)
