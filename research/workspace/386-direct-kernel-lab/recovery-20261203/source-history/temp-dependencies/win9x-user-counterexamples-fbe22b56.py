from pathlib import Path
ns={'__file__':str(Path(__file__).with_name('win9x-user-cpl3-tests.py'))}
exec(Path(ns['__file__']).read_text().split('controls=[]')[0],ns)
globals().update(ns)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text())
results=[]
def stock(system,name):
 row=next(r for r in rows if r['system']==system and r['name']==name)
 return lab.pefile.PE(row['path']),row
def prepare(image):
 c=CPU(image);u=c.u;u.reg_write(UC_X86_REG_EFLAGS,0x202);u.reg_write(UC_X86_REG_ESP,SP);u.reg_write(UC_X86_REG_EBP,0x208100)
 u.mem_write(SP,struct.pack('<I',END));return c
def execute_bound(p,start,cas,fast,slow,old,interference,replacement,regs):
 output=[]
 for variant in ['original','proposed replacement']:
  c=prepare(p.get_memory_mapped_image());u=c.u
  for reg,value in regs.items():u.reg_write(reg,value)
  u.mem_write(0x202000,struct.pack('<I',old));seen=[];injected=[]
  if variant!='original':u.mem_write(BASE+start,lab.asm(replacement,BASE+start))
  def hook(uc,address,size,_):
   if address in [BASE+fast,BASE+slow]:seen.append(hex(address-BASE));uc.emu_stop();return
   i=next(lab.MD.disasm(bytes(uc.mem_read(address,size)),address))
   if not injected and ('cmpxchg'in i.mnemonic or i.mnemonic in ['lock inc','xchg']):
    uc.mem_write(0x202000,struct.pack('<I',interference));injected.append(hex(address-BASE))
  u.hook_add(UC_HOOK_CODE,hook);u.emu_start(BASE+start,END,count=100)
  assert not c.events and seen and injected
  output.append({'variant':variant,'memory':int.from_bytes(u.mem_read(0x202000,4),'little'),'exit_rva':seen[0],'interference_before_rva':injected[0]})
 return output
p,row=stock('98se','odbc32.dll')
v=execute_bound(p,0x8475,0x8494,0x849c,0x240d8,0x3fe,0x3ff,
 'mov esi,[edi];cmp esi,ebx;jae '+hex(BASE+0x240d8)+';lock inc dword ptr [edi];jmp '+hex(BASE+0x849c),
 {UC_X86_REG_EDI:0x202000,UC_X86_REG_EBX:0x3ff})
assert v[0]['memory']==0x3ff and v[0]['exit_rva']=='0x240d8'and v[1]['memory']==0x400
results.append({'case':'ODBC counter cap','system':'98se','source_sha256':row['sha256'],'CAS_rva':'0x8494','interference':'count 0x3fe -> 0x3ff immediately before atomic update','outcomes':v,'decision':'Reject LOCK INC: the count limit must be tested again after a failed comparison.'})
v=execute_bound(p,0x84de,0x84fc,0x8504,0x24288,1,2,
 'mov edi,[esi];cmp edi,1;jne '+hex(BASE+0x24288)+';xor edx,edx;xchg [esi],edx;jmp '+hex(BASE+0x8504),
 {UC_X86_REG_ESI:0x202000})
assert v[0]['memory']==2 and v[0]['exit_rva']=='0x24288'and v[1]['memory']==0
results.append({'case':'ODBC conditional reset','system':'98se','source_sha256':row['sha256'],'CAS_rva':'0x84fc','interference':'count 1 -> 2 immediately before atomic update','outcomes':v,'decision':'Reject XCHG: it erases a state that the original comparison preserves.'})
p,row=stock('me','msdart32.dll');out=[]
for variant in ['original','exchange then initialize link']:
 c=prepare(p.get_memory_mapped_image());u=c.u;head=0x202000;oldnode=0x202100;newnode=0x202200;frame=0x208100
 for r,v in [(UC_X86_REG_EDI,head),(UC_X86_REG_EBX,newnode),(UC_X86_REG_ESI,head),(UC_X86_REG_ECX,newnode)]:u.reg_write(r,v)
 u.mem_write(head,struct.pack('<I',oldnode));u.mem_write(newnode,struct.pack('<I',0xdeadc0de));u.mem_write(frame-4,struct.pack('<I',head));u.mem_write(frame+12,struct.pack('<I',newnode));observed=[]
 if variant=='original':start=BASE+0x1ee2;finish=BASE+0x18d8;observe=BASE+0x1ef6
 else:
  start=BASE+0x1000;code=lab.asm('xchg [esi],ecx;mov [ebx],ecx;ret',start);u.mem_write(start,code);finish=END
  observe=start+next(lab.MD.disasm(code,start)).size
 def hook(uc,address,size,_):
  if address==observe:
   assert int.from_bytes(uc.mem_read(head,4),'little')==newnode
   observed.append(int.from_bytes(uc.mem_read(newnode,4),'little'))
 u.hook_add(UC_HOOK_CODE,hook);u.emu_start(start,finish,count=100);assert not c.events and observed
 out.append({'variant':variant,'consumer_reads_next_after_publication':hex(observed[0]),'final_next':hex(int.from_bytes(u.mem_read(newnode,4),'little'))})
assert out[0]['consumer_reads_next_after_publication']=='0x202100'and out[1]['consumer_reads_next_after_publication']=='0xdeadc0de'and out[0]['final_next']==out[1]['final_next']
results.append({'case':'Linked list publication ordering','system':'me','file':'MSDART32.DLL','source_sha256':row['sha256'],'CAS_rva':'0x1ef2','outcomes':out,'decision':'Reject XCHG then link: another thread can see an uninitialized link, even though final memory matches.'})
slotcases=[]
for system,start,stop,increment_call,increment_iat in [('98se',0x22451,0x2245e,0x2248d,0x1f4ba158),('me',0x2ca21,0x2ca2e,0x2ca60,0x1f7d10d4)]:
 p,row=stock(system,'odbc32.dll');variants=[]
 # Resolve the actual import at the instruction; do not infer a binary flag.
 impnames={i.address:i.name.decode()for d in p.DIRECTORY_ENTRY_IMPORT for i in d.imports if i.name}
 # The Me slow path is found by the identical instruction sequence near the loop.
 window=list(lab.MD.disasm(p.get_data(stop,100),stop));inc=[]
 for i in window:
  if i.mnemonic=='call'and i.operands[0].type==lab.capstone.x86.X86_OP_MEM:
   ptr=i.operands[0].mem.disp
   if impnames.get(ptr)=='InterlockedIncrement':inc.append({'rva':hex(i.address),'IAT_VA':hex(ptr),'import':'KERNEL32!InterlockedIncrement'})
 assert inc,(system,[(i.mnemonic,i.op_str)for i in window])
 for variant in ['original CAS call','proposed XCHG']:
  c=prepare(p.get_memory_mapped_image());u=c.u;u.reg_write(UC_X86_REG_ESI,0x201ffc);u.mem_write(0x202000,struct.pack('<I',2))
  if variant!='original CAS call':u.mem_write(BASE+start,lab.asm('lea ecx,[esi+4];mov eax,1;xchg [ecx],eax;jmp '+hex(BASE+stop),BASE+start))
  u.emu_start(BASE+start,BASE+stop,count=100);assert not c.events and u.reg_read(UC_X86_REG_EIP)==BASE+stop
  variants.append({'variant':variant,'return_value':u.reg_read(UC_X86_REG_EAX),'memory':int.from_bytes(u.mem_read(0x202000,4),'little')})
 assert variants[0]['memory']==2 and variants[1]['memory']==1 and variants[0]['return_value']==variants[1]['return_value']==2
 slotcases.append({'system':system,'source_sha256':row['sha256'],'CAS_call_rva':hex(start+8),'slow_path_increment':inc,'outcomes':variants})
results.append({'case':'ODBC slot count is not a closed 0/1 flag','systems':slotcases,'decision':'Reject XCHG. The slow path calls InterlockedIncrement on the same slot field, so 2 is a reachable value; CAS 0->1 preserves it while XCHG 1 destroys it.'})
p,row=stock('me','shlwapi.dll');globalptr=0x631c7184;oldbuffer=0x202100;newbuffer=0x202200;out=[]
names={i.address:i.name.decode()for d in p.DIRECTORY_ENTRY_IMPORT for i in d.imports if i.name};assert names[0x63181390]=='LocalFree'
for variant in ['original CAS call','proposed XCHG']:
 c=prepare(p.get_memory_mapped_image());u=c.u;u.mem_map(globalptr&~4095,4096);u.mem_write(globalptr,struct.pack('<I',oldbuffer));u.reg_write(UC_X86_REG_ESI,newbuffer)
 if variant!='original CAS call':u.mem_write(BASE+0x2af6a,lab.asm('mov ecx,'+hex(globalptr)+';mov eax,esi;xchg [ecx],eax;jmp '+hex(BASE+0x2af77),BASE+0x2af6a))
 u.emu_start(BASE+0x2af6a,BASE+0x2af77,count=100);assert not c.events and u.reg_read(UC_X86_REG_EAX)==oldbuffer
 retained=int.from_bytes(u.mem_read(globalptr,4),'little');out.append({'variant':variant,'global_buffer_after_operation':hex(retained),'following_nonzero_return_branch':'LocalFree(newbuffer)','global_points_to_buffer_about_to_be_freed':retained==newbuffer})
assert not out[0]['global_points_to_buffer_about_to_be_freed']and out[1]['global_points_to_buffer_about_to_be_freed']
results.append({'case':'SHLWAPI lazy buffer publication and losing-allocation cleanup','system':'me','source_sha256':row['sha256'],'CAS_call_rva':'0x2af72','outcomes':out,'decision':'Reject XCHG: the losing thread frees its candidate buffer, so unconditionally publishing that buffer would leave a dangling global pointer. The LocalFree branch is read from the original binary, not executed as a Windows heap operation.'})
record={'CPL':3,'IOPL':0,'passed_counterexamples':len(results),'cases':results,'scope':'Original binary slices versus deliberately naive replacement candidates. Context-preserving memory interference or a consumer observation is modeled at the atomic operation. These candidates were NOT written to any Windows payload or ISO.'}
(O/'rejected-replacements-tests.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
