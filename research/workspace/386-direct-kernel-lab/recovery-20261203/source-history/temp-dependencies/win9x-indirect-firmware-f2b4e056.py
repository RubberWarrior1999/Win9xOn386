from pathlib import Path
import collections,hashlib,json,struct,textwrap
source=Path(__file__).with_name('win9x-indirect-le.py');ns={};exec(source.read_text().split('for row in rows:')[0],ns);globals().update(ns)
from unicorn import UC_HOOK_CODE,UC_HOOK_MEM_READ
from unicorn.x86_const import *
body=textwrap.dedent(source.read_text().split(' try:\n')[1].split('  def valid')[0]);reports=[]
for row in rows:
 if row['name'].lower()not in ['t20n3.vxd','t30n3.vxd','ctndw.vxd','smc8100w.vxd']:continue
 scope={'row':row,**{k:v for k,v in ns.items()if k!='row'}};exec(body,scope);buffers=scope['buffers'];fix=scope['fix'];buf=buffers[1];name=row['name'].lower()
 if name=='smc8100w.vxd':
  marker=b'@(#) SMC 83c825D Token Ring Controller Microcode';marker_at=buf.find(marker);assert marker_at>=0
  # The pointer is stored in adapter context +0xAB and the consumer reads it.
  start=next(t[1]for key,t in fix.items()if key[0]==1 and t[0]==1 and marker_at<t[1]<marker_at+128);end=start+0x2000
  assert end<=len(buf)and buf[start+0x1ffd]>=0x54
  assert buf[0x77c:0x782]==bytes.fromhex('c786ab000000')and fix[(1,0x782)]==(1,start)
  assert buf[0x5ffd:0x6006]==bytes.fromhex('8b45088b80ab000000')
  codeobj=1;entry=0x6055;stop=0x60b0;blocks=[{'header':hex(marker_at),'data_start':start,'data_end':end,'bytes':0x2000}];expected=None
 else:
  order='big'if name=='ctndw.vxd'else'little';unit=1 if order=='big'else 2
  magic=bytes.fromhex('0000b0004000'if unit==1 else'000000b00020')
  starts=sorted({t[1]for t in fix.values()if t[0]==1 and buf[t[1]:t[1]+6]==magic});assert len(starts)==1,(name,starts)
  start=starts[0];cursor=start;blocks=[]
  for k in range(64):
   assert cursor+6<=len(buf);a=int.from_bytes(buf[cursor:cursor+2],order);d=int.from_bytes(buf[cursor+2:cursor+4],order);count=int.from_bytes(buf[cursor+4:cursor+6],order);data=cursor+6;stopdata=data+count*unit
   assert stopdata<=len(buf);blocks.append({'header':hex(cursor),'address_hi':a,'address_lo':d,'count':count,'unit_bytes':unit,'data_start':data,'data_end':stopdata,'bytes':count*unit});cursor=stopdata
   if count==0:break
  else:raise AssertionError('missing terminal block')
  end=cursor;expected=b''.join(buf[z['data_start']:z['data_end']]for z in blocks)
  if name=='ctndw.vxd':codeobj=1;entry=0x2d8f;stop=0x2e83
  else:
   found=[]
   for obj,data in buffers.items():
    at=data.find(bytes.fromhex('8bc783c702668b0050'))
    if at>=0:found.append((obj,at))
   assert len(found)==1,(name,found);codeobj,entry=found[0];ins=list(lab.MD.disasm(buffers[codeobj][entry:entry+100],entry));stop=next(i.operands[0].imm for i in ins if i.mnemonic=='je')
 # Isolated instruction emulator: only the original reader/checksum code runs.
 # Hardware helper calls are intercepted; no real I/O or Windows VM is used.
 u=lab.Uc(lab.UC_ARCH_X86,lab.UC_MODE_32);bases={1:0}
 u.mem_map(0,(len(buf)+4095)&~4095);u.mem_write(0,buf)
 if codeobj!=1:
  bases[codeobj]=0x100000;code=buffers[codeobj];u.mem_map(0x100000,(len(code)+4095)&~4095);u.mem_write(0x100000,code)
 base=bases[codeobj];u.mem_map(0x600000,4096);u.mem_map(0x800000,0x10000);sp=0x808000;frame=0x808100
 u.reg_write(UC_X86_REG_ESP,sp);u.reg_write(UC_X86_REG_EBP,frame);u.reg_write(UC_X86_REG_ESI,0x600000);u.reg_write(UC_X86_REG_EDI,start);u.reg_write(UC_X86_REG_EFLAGS,0x202)
 u.mem_write(0x60013a,struct.pack('<I',0x300));u.mem_write(frame+8,struct.pack('<I',0x600000));u.mem_write(frame-12,struct.pack('<I',start))
 candidate=[{'object':int(s['block'].split('object')[-1]),'offset':s['address'],'instruction':s['instruction']}for s in row['sites']if s['block']=='LE/object1'and start<=int(s['address'],0)<end]
 # Block labels are retained independently from a particular scanner label.
 if not candidate:candidate=[{'object':1,'offset':s['address'],'instruction':s['instruction']}for s in row['sites']if s['block'].endswith('object1')and start<=int(s['address'],0)<end]
 expected_addresses={int(s['offset'],0)for s in candidate};read=set();executed=set();output=bytearray();helper_calls=0
 reader=list(lab.MD.disasm(buffers[codeobj][entry:stop],entry));call_targets={i.operands[0].imm for i in reader if i.mnemonic=='call'and i.operands[0].type==lab.capstone.x86.X86_OP_IMM}
 def memory(uc,access,address,size,value,user):
  for a in expected_addresses:
   if address<=a<address+size:read.add(a)
 def hook(uc,address,size,user):
  global helper_calls
  assert not(start<=address<end),'Firmware was fetched as x86 code'
  executed.add(address)
  if address-base not in call_targets:return
  helper_calls+=1;esp=uc.reg_read(UC_X86_REG_ESP);ret=int.from_bytes(uc.mem_read(esp,4),'little')
  if name=='ctndw.vxd':
   if address-base==0x2b88:
    ctx,port,pointer,n=struct.unpack('<4I',uc.mem_read(esp+4,16));assert ctx==0x600000 and port==0x22;data=bytes(uc.mem_read(pointer,n));output.extend(data)
    for a in expected_addresses:
     if pointer<=a<pointer+n:read.add(a)
    cleanup=16
   else:assert address-base==0x317f;cleanup=12
  else:
   ctx,port,value=struct.unpack('<3I',uc.mem_read(esp+4,12));assert ctx==0x600000
   if port==0x302:output.extend(struct.pack('<H',value&65535))
   cleanup=12
  uc.reg_write(UC_X86_REG_ESP,esp+4+cleanup);uc.reg_write(UC_X86_REG_EIP,ret)
 u.hook_add(UC_HOOK_CODE,hook);u.hook_add(UC_HOOK_MEM_READ,memory);u.emu_start(base+entry,base+stop,count=1000000)
 assert u.reg_read(UC_X86_REG_EIP)==base+stop,(name,hex(u.reg_read(UC_X86_REG_EIP)))
 assert expected_addresses and read==expected_addresses,(name,expected_addresses,read)
 if expected is not None:assert bytes(output)==expected,(name,len(output),len(expected))
 report={'system':row['system'],'file':row['name'],'source_sha256':row['sha256'],'source':row['path'],'firmware_object':1,'range_start':hex(start),'range_end_exclusive':hex(end),'blocks':blocks,
  'reader_object':codeobj,'reader_entry':hex(entry),'reader_stop':hex(stop),'candidate_sites':candidate,'candidate_sites_consumed_as_data':len(read),'candidate_sites_fetched_as_x86':0,'helper_calls':helper_calls,
  'output_payload_bytes':len(output),'output_sha256':hashlib.sha256(output).hexdigest()if output else None,'payload_matches_original':bytes(output)==expected if expected is not None else None,
  'scope':'Original decoder/downloader/checksum slice with stubbed hardware helpers. This demonstrates these byte ranges are data inputs to that routine; it is not full device testing or a proof against every hypothetical jump into data.'}
 reports.append(report);print(row['system'],row['name'],'data sites',len(read),'output',len(output),flush=True)
(O/'firmware-data-tests.json').write_text(json.dumps(reports,indent=2));print('data sites total',sum(r['candidate_sites_consumed_as_data']for r in reports),flush=True)
