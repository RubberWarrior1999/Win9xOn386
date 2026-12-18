"""Recover an already built, held ROM after launcher timeout; never spawn a VM."""
from common import *
from resources import require,sample
import sys,types,struct,time,statistics
cpu,path=sys.argv[1:3];case=O/f'timing09C3-block-{path}'/cpu;protocol=json.loads((case/'protocol.json').read_text());assert not (case/'results.json').exists();uid=bytes.fromhex(protocol['run_id']);slots=protocol['slots'];pairs=protocol['pairs'];value=0x8000 if path=='taken' else 0x1000
vm=types.ModuleType('e_resume_rom');vm.__file__=str(P.parent/'86box-eisa-master-local/vmctl.py');exec(compile(Path(vm.__file__).read_text(),vm.__file__,'exec'),vm.__dict__)
c=vm.Client(case);initial=c.command('info');assert initial['held'] and initial['ms']==0;write(str(case.relative_to(O)/'startup-recovery.json'),{'classification':'launcher_timeout_not_ROM_failure','same_never_stepped_process':True,'new_VM_created':False,'initial':initial})
def readmem(a,n):return bytes.fromhex(c.command(f'memr {a} {n} bus 1')['data'])
try:
 result=None
 for tick in range(240):
  c.command('step 500');raw=readmem(0x70000,32+4*len(slots))
  if raw[:4]==b'CPT2' and raw[16:32]==uid and struct.unpack_from('<I',raw,4)[0]==1:
   assert struct.unpack_from('<I',raw,8)[0]==len(slots);ticks=struct.unpack_from('<'+'I'*len(slots),raw,32);assert all(0<t<65535 for t in ticks);controls=[]
   for k,(name,old,new,alignment) in enumerate(pairs):
    snaps=[struct.unpack('<9I',readmem(0x73000+(k*2+v)*64,36)) for v in [0,1]];assert snaps[0][:8]==snaps[1][:8] and (snaps[0][8]^snaps[1][8])&0xcd5==0
    assert snaps[0][:8]==(0x82003,0x82c66,0x13372000,0x8fffc,0x12341000,0x2468abef,0x13573000,0x89ab0000+value)
    controls.append({'case':name,'full_GPR_flags_pair_match':True,'snapshots':snaps})
   rows=[dict(x,PIT_ticks=t) for x,t in zip(slots,ticks)];summary=[];hz=initial['cpu_hz']
   for name,old,new,alignment in pairs:
    for u in [1,4,16]:
     aa=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==0];bb=[x['PIT_ticks'] for x in rows if x['case']==name and x['unroll']==u and x['variant']==1];factor=hz/1193182/256/u
     summary.append({'case':name,'unroll':u,'old_median_ticks':statistics.median(aa),'new_median_ticks':statistics.median(bb),'cycles_saved_per_operation':(statistics.median(aa)-statistics.median(bb))*factor,'empirical_cycle_range':[(min(aa)-max(bb))*factor,(max(aa)-min(bb))*factor],'not_a_statistical_confidence_interval':True})
   result={'cpu':cpu,'run_id':uid.hex(),'info':c.command('info'),'rows':rows,'summary':summary,'untimed_native_full_state_controls':controls,'same_caller_and_body':True,'captures_outside_timer':True,'all_outliers_retained':True,'model_only':True,'host_window_visible':False,'Jcc_outcome':path,'full25byte_memory_block':True,'recovered_same_held_execution':True};write(str(case.relative_to(O)/'results.json'),result);print(cpu,path,[(x['case'],x['unroll'],round(x['cycles_saved_per_operation'],4)) for x in summary],flush=True);break
  if tick>=20 and tick%20==0:c.command('key down 0x3b');c.command('key up 0x3b')
  if tick%40==0:print('Recovered ROM',cpu,(tick+1)*500,'ms',flush=True)
 if result is None:write(str(case.relative_to(O)/'pending.json'),{'classification':'ROM_instrument_timeout_not_Windows_failure','info':c.command('info')})
finally:
 try:c.command('quit')
 except Exception:pass
 c.close();sample('recovered-ROM-closed',True)
