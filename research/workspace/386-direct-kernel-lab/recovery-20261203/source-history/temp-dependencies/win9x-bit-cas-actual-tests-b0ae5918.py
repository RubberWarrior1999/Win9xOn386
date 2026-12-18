from pathlib import Path
import json,struct
source=Path(__file__).with_name('win9x-user-cpl3-tests.py');ns={'__file__':str(source)};exec(source.read_text().split('controls=[]')[0],ns);globals().update(ns)
O=P/'bit-cas-review';inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());cases=[]
for system,at,entry,post in [('98fe',0x2477,0x2470,0x247d),('98se',0x25c5,0x25be,0x25cb),('me',0x25b2,0x25ab,0x25b8)]:
 row=next(r for r in inventory if r['system']==system and r['name']=='acpi.sys');p=lab.pefile.PE(row['path']);results=[]
 for old in [0,1,2,3,0xffffffff]:
  out=[]
  for kind in ['original two-bit CAS','candidate single LOCK BTR bit 0']:
   c=CPU(p.get_memory_mapped_image());u=c.u;u.reg_write(UC_X86_REG_ECX,0x200000);u.reg_write(UC_X86_REG_ESP,SP);u.reg_write(UC_X86_REG_EFLAGS,0x202);u.mem_write(0x200000,struct.pack('<I',old))
   if kind!='original two-bit CAS':u.mem_write(BASE+entry,lab.asm('lock btr dword ptr [ecx],0;setc al;movzx eax,al;jmp '+hex(BASE+post+3),BASE+entry))
   u.emu_start(BASE+entry,BASE+post+3,count=40);assert not c.events
   out.append({'variant':kind,'memory':int.from_bytes(u.mem_read(0x200000,4),'little'),'returned_old_bit_0':u.reg_read(UC_X86_REG_EAX)})
  assert out[0]['returned_old_bit_0']==out[1]['returned_old_bit_0']==old&1
  assert out[0]['memory']==old&0xfffffffc and out[1]['memory']==old&0xfffffffe
  results.append({'old':old,'outcomes':out,'same_update':out[0]['memory']==out[1]['memory']})
 cases.append({'system':system,'file':'ACPI.SYS','source_sha256':row['sha256'],'CAS_rva':hex(at),'cases':results,'decision':'Reject a single BTR: old bit 0 is sufficient for the later branch, but the atomic update clears bits 0 AND 1. Existing guarded LOCK AND fallback retained.'})

row=next(r for r in inventory if r['system']=='me'and r['name']=='ntkern.vxd');b=Path(row['path']).read_bytes();h=int.from_bytes(b[60:64],'little');obj=lab.LEObject(b,h,0);buf=obj.read(0,obj.size);native=[]
for expected,actual in [(1,1),(1,5),(4,4),(0,0)]:
 out=[]
 for kind in ['original conditional helper','candidate BTR returning CF']:
  c=CPU(buf);u=c.u;u.reg_write(UC_X86_REG_ESP,SP);u.mem_write(SP,struct.pack('<2I',END,0x202000));u.mem_write(0x202000,struct.pack('<2I',0x200000,expected));u.mem_write(0x200000,struct.pack('<I',actual))
  if kind!='original conditional helper':u.mem_write(BASE+0xbb97,lab.asm('mov ecx,[esp+4];mov edx,[ecx];xor eax,eax;lock btr dword ptr [edx],0;setc al;ret 4',BASE+0xbb97))
  u.emu_start(BASE+0xbb97,END,count=40);assert not c.events
  out.append({'variant':kind,'memory':int.from_bytes(u.mem_read(0x200000,4),'little'),'return_boolean':u.reg_read(UC_X86_REG_EAX)})
 assert out[0]['return_boolean']==int(expected==actual)
 native.append({'expected':expected,'actual':actual,'outcomes':out})
assert native[1]['outcomes'][0]['memory']!=native[1]['outcomes'][1]['memory'];assert native[2]['outcomes'][0]['return_boolean']!=native[2]['outcomes'][1]['return_boolean']
cases.append({'system':'me','file':'NTKERN.VXD','source_sha256':row['sha256'],'CAS_rva':'0xbbb8','cases':native,'decision':'Reject BTR returning the old bit: this helper returns full-word comparison SUCCESS, not the previous bit, and it has no pure retry loop.'})

# Independent positive reference: the supplied Server 2003 FLTMGR function.
path=R/'server2003-386-port/source/modules/fltmgr.sys';p=lab.pefile.PE(path);base=p.OPTIONAL_HEADER.ImageBase;src=p.get_memory_mapped_image();dst=bytearray(src);replacement=lab.asm('lock bts dword ptr [esi],0;setc al',base+0x1a02d);assert len(replacement)<=12;dst[0x1a02d:0x1a039]=replacement.ljust(12,b'\x90')
a=CPU(src,base);c=CPU(bytes(dst),base);count=0;profile=('reference',True,True,0x500)
for old in [0,1,2,3,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]:
 for flags in [0x202,0xcd7]:
  for align in range(4):
   for inject in [False,True]:
    x=a.run(base+0x1a020,END,old,0,flags,profile,False,align=align,inject=inject);y=c.run(base+0x1a020,END,old,0,flags,profile,False,align=align,inject=inject);assert x==y,(old,flags,align,inject,x,y);count+=1
kernel_refs=[]
for name,file,at,common in [('NTOSKRNL','ntoskrnl.exe',0x1177e3,0x117810),('NTKRNLMP','ntkrnlmp.exe',0x12636b,0x126398)]:
 path2=R/'server2003-386-port/source/sp2-verified'/file;q=lab.pefile.PE(path2);qbase=BASE;image=q.get_memory_mapped_image();modified=bytearray(image);first=at-6;last=at+6
 replacement=lab.asm('lock btr dword ptr [ecx],3;setc al;shl al,3',qbase+first);assert len(replacement)<=last-first;modified[first:last]=replacement.ljust(last-first,b'\x90');a=CPU(image,qbase);b=CPU(bytes(modified),qbase);n=0
 for old in [0,1,7,8,9,0x80000008,0xfffffff7,0xffffffff]:
  for flags in [0x202,0xcd7]:
   for align in range(4):
    for inject in [False,True]:
     out=[]
     for c in [a,b]:
      u=c.u;u.mem_write(0x200000,bytes(0x1000));u.mem_write(0x207000,bytes(0x2000));objptr=0x200000+align;head=objptr+0x240;child=0x200500;output=0x200700;frame=0x208000;u.mem_write(head,struct.pack('<I',old));u.mem_write(objptr+0x204,struct.pack('<I',child));u.mem_write(child+4,bytes([4,5,6,7]));u.mem_write(child+8,struct.pack('<I',0x12345678));u.mem_write(frame-8,struct.pack('<II',0x200a00,0x200900));u.mem_write(frame+12,struct.pack('<I',output))
      for reg,value in [(UC_X86_REG_ESP,0x207800),(UC_X86_REG_EBP,frame),(UC_X86_REG_EDI,objptr),(UC_X86_REG_EAX,0xabcdef01),(UC_X86_REG_EBX,0x88776655),(UC_X86_REG_ECX,0x1234),(UC_X86_REG_EDX,0x99887766),(UC_X86_REG_ESI,0x200c00)]:u.reg_write(reg,value)
      u.reg_write(UC_X86_REG_EFLAGS,flags);c.events=[];c.config={};injected=[]
      def hook(uc,address,size,user):
       if inject and not injected and uc.reg_read(UC_X86_REG_EFLAGS)&0x200:
        i=next(lab.MD.disasm(bytes(uc.mem_read(address,size)),address))
        if 'cmpxchg'in i.mnemonic or i.mnemonic=='lock btr':uc.mem_write(head,struct.pack('<I',(old+7)&0xffffffff));injected.append(True)
      handle=u.hook_add(UC_HOOK_CODE,hook);u.emu_start(qbase+at-15,qbase+common+6,count=100);u.hook_del(handle);assert not c.events and u.reg_read(UC_X86_REG_EIP)==qbase+common+6
      out.append(([u.reg_read(reg)for reg in lab.REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(0x200000,0x1000)),bytes(u.mem_read(frame-16,40))))
     assert out[0]==out[1],(name,old,flags,align,inject,out);n+=1
 kernel_refs.append({'file':name,'source_sha256':lab.sha(path2.read_bytes()),'CAS_rva':hex(at),'operation':'LOCK BTR bit 3 plus materializing the bit for the original TEST AL,8','comparisons':n,'comparison_point':'Common continuation immediately after OR EAX,-1 overwrites the old value; all GPRs, EFLAGS and live data agree there. Not a complete kernel-function return or guest boot test.','files_modified':0})
result={'Windows_9x_rejected_candidates':cases,'Windows_9x_test_inputs':19,'Server_2003_FLTMGR_positive_reference':{'source':str(path),'source_sha256':lab.sha(path.read_bytes()),'CAS_rva':'0x1a033','proposed_operation':'LOCK BTS bit 0 plus materializing CF for the existing TEST','whole_function_comparisons':count,'comparison':'All GPRs, EFLAGS, destination memory and live stack at function return in CPL3 instruction fixtures. Original kernel scheduling/device behavior is not emulated.','files_modified':0},'Server_2003_kernel_positive_references':kernel_refs,'new_Windows_9x_sites_patched':0,'scope':'All candidate edits were in instruction-emulator memory only. No Server or Windows 9x file/ISO was changed.'}
(O/'actual-case-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'Win9x_counterexample_inputs':19,'Server_FLTMGR_whole_function_comparisons':count,'Server_kernel_continuation_comparisons':sum(r['comparisons']for r in kernel_refs),'Windows_files_changed':0},indent=2))
