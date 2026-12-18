"""Compose PageCommit with its real D288h helper, retaining deeper pressure cut."""
from pathlib import Path
import sys,json,struct,datetime,hashlib
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE,modules
import unicorn as U
from unicorn.x86_const import *
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
bases={o['object']:o['object']*0x100000 for o in le.objects}
assert le.target(7,0x15f2)==(1,0xd288)
assert le.target(1,0xd29f)==(1,0)
assert le.target(1,0xd2aa)==(1,0x6608) and le.target(1,0xd2b0)==(1,0x6610)
assert le.at(1,0xd290,7).hex()=='8b3485000080ff'
assert le.at(1,0xd2b8,5).hex()=='e89e100000'
rows=[]
for mask in [0x188,0x88]:
 for alias in [False,True]:
  for data_lock in [0,1]:
   for table_lock in [0,1,0xffffff80]:
    if alias and table_lock!=data_lock:continue
    for pressure in ['below-threshold','reclaim-success','reclaim-failure']:
     u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
     for o in [1,7]:
      b=bytearray(le.buffers[o]);u.mem_map(bases[o],(len(b)+4095)&~4095)
      for f in le.records:
       if f['source'][0]!=o or f['source_type'] not in [7,8]:continue
       assert f['target'] and f['additive'] is None
       at=f['source'][1];v=bases[f['target'][0]]+f['target'][1]
       if f['source_type']==8:v-=bases[o]+at+4
       struct.pack_into('<I',b,at,v&0xffffffff)
      u.mem_write(bases[o],bytes(b))
     u.mem_map(0x3000000,0x20000);u.mem_map(0x4000000,0x20000)
     u.mem_map(0xff810000,0x1000)
     bp=0x301f000;db=0x4000000;data_frame=db+0x100;pte=0x4001000
     table_PFN=0x10 if alias else 0x123;table_frame=db+(table_PFN<<4)
     def put(a,v):u.mem_write(a,struct.pack('<I',v&0xffffffff))
     def get(a):return struct.unpack('<I',u.mem_read(a,4))[0]
     put(bp+8,0xc1000);put(bp+0x10,pte);put(bp+0x14,0x4003000);put(bp+0x18,0x20060080)
     put(data_frame+8,data_lock);put(table_frame+8,table_lock)
     put(pte,0x10003)
     aperture=(0xff800000+((pte>>12)*4))&0xffffffff
     assert aperture==0xff810004
     put(aperture,(table_PFN<<12)|3)
     put(bases[1],db);put(bases[1]+0x62d0,mask)
     count_before=4;limit=10 if pressure=='below-threshold' else 4
     put(bases[1]+0x6608,count_before);put(bases[1]+0x6610,limit)
     u.reg_write(UC_X86_REG_EBP,bp);u.reg_write(UC_X86_REG_ESP,bp-0x80)
     u.reg_write(UC_X86_REG_EAX,data_frame)
     events=[];stops=[];reclaims=[]
     def code(uc,at,size,data):
      if at in [bases[1]+0xd288,bases[7]+0x15fe]:
       events.append(dict(PC=hex(at),data_frame_lock=get(data_frame+8),table_page_frame_lock=get(table_frame+8)))
      if at==bases[1]+0xe35b:
       sp=uc.reg_read(UC_X86_REG_ESP);assert get(sp+4)==1
       value=int(pressure=='reclaim-success');reclaims.append(value)
       uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_EIP,get(sp));uc.reg_write(UC_X86_REG_ESP,sp+8)
      elif at in [bases[7]+0x160e,bases[7]+0x1694]:stops.append(at-bases[7]);uc.emu_stop()
     u.hook_add(U.UC_HOOK_CODE,code);u.emu_start(bases[7]+0x15c2,0,count=300)
     called=data_lock==0;reclaim=called and table_lock==0 and pressure!='below-threshold'
     success=not (reclaim and pressure=='reclaim-failure')
     assert len(reclaims)==int(reclaim)
     assert stops==([0x160e] if success else [0x1694])
     expected_table=table_lock
     if called and success and table_lock<0xffffff80:expected_table=(table_lock+1)&0xffffffff
     if alias:
      expected_data=(expected_table+1)&0xffffffff if called and success else expected_table
      expected_table=expected_data
     else:expected_data=(data_lock+1)&0xffffffff if called and success else data_lock
     assert get(data_frame+8)==expected_data and get(table_frame+8)==expected_table
     assert get(bases[1]+0x6608)==count_before+int(called and success and table_lock==0)
     assert get(pte)==0x10003 and get(aperture)==(table_PFN<<12)|3
     assert get(bp+8)==0xc1001 and u.reg_read(UC_X86_REG_ESI)==data_frame
     rows.append(dict(mask=hex(mask),data_and_table_frame_alias=alias,initial_data_lock=hex(data_lock),initial_table_lock=hex(table_lock),
                      pressure=pressure,PageLock_called=called,reclaim_cut_returns=reclaims,events=events,
                      final_data_lock=hex(get(data_frame+8)),final_table_page_lock=hex(get(table_frame+8)),stop=hex(stops[0])))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),stock_VMM_SHA256=r['source_sha256'],passed=len(rows),controls=rows,
 helper=dict(object=1,offset='0xd288',bytes=le.at(1,0xd288,0x59).hex(),call_from=[7,'0x15f1'],
             translation='arg>>12 indexes DWORD aperture FF800000h; PTE PFN>>12 then*16 indexes physical frame metadata using pointer at1:0'),
 new_closure=['The real helper resolves the frame for the PAGE CONTAINING its pointer argument, not simply the data-frame descriptor supplied to PageCommit.',
              'PageCommit passes its PTE pointer. Its own data-frame lock and the page containing the PTE are separately tracked; equality requires an explicit alias case.',
              'Actual helper preserves ESI, updates lock accounting, and returns success/failure. PageCommit increments its own descriptor only after success.',
              'A saturated table-frame lock counter is preserved; pressure failure returns to caller cleanup. Synthetic alias case exercises both increments on one descriptor.'],
 removed_cut='D288h PageLock body now executes actual stock instructions instead of a success/failure stub.',
 remaining_cuts=['Frame-in result, global initialization and recursive aperture contents supplied explicitly.',
                 'E35Bh memory-pressure worker remains an explicit return0/1 cut; no actual reclaim, nested faults or interrupt interleavings.',
                 'Ordinary valid mapped private RAM, no actual Windows page tables or live residency established.'],
 no_actual_PDE_PTE_repair=True,no_Windows_or_ISO_writes=True,admitted=False)
q=N/'VMM-PageCommit-actual-PageLock-controls.json';assert not q.exists();q.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(new_composed_controls=len(rows),real_PageLock_executed=True,distinct_and_alias_frames_tested=True,admitted=False)))
