from pathlib import Path
import json,sys,struct,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/bswap-caves';O.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,keystone
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);reports=[]
for r in json.loads((P/'r6/second-pass/bswap/build.json').read_text()):
 b=Path(r['baseline']).read_bytes();p=pefile.PE(data=b);caves=[]
 relocs={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type}
 exports={e.address for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder}
 for s in r['sites']:
  start=s['guard_rva']+len(bytes.fromhex(s['guard_hex']));end=s['native_rva'];raw=p.get_data(start,end-start)
  assert all(v==0x90 for v in raw)and not any(start<=x<end for x in relocs|exports)
  caves.append((start,end-start))
 items=[('label','entry'),('asm','pushfd'),('asm','pushad'),('asm','pushfd'),('asm','pop ecx'),('asm','mov eax,ecx'),('asm','xor eax,0x40000'),('asm','push eax'),('asm','popfd'),('asm','pushfd'),('asm','pop eax'),('asm','push ecx'),('asm','popfd'),('asm','xor eax,ecx'),('asm','test eax,0x40000'),('jcc','done'),('call','getpc'),('label','getpc'),('asm','pop ebx'),('pic','sub ebx,0x12345678')]
 for site in r['sites']:
  payload=bytes.fromhex(site['replacement_entry_hex']);items += [('asm',f'mov dword ptr [ebx+{site["entry_rva"]}],{int.from_bytes(payload[:4],"little")}'),('asm',f'mov byte ptr [ebx+{site["entry_rva"]+4}],{payload[4]}')]
 items += [('label','done'),('asm','popad'),('asm','popfd'),('exit',r['original_init_rva'])]
 lengths=lambda item:0 if item[0]=='label'else 6 if item[0]=='jcc'else 5 if item[0]in ['call','exit']else len(ks.asm(item[1],addr=0)[0])
 assigned=[];labels={};pending=[];ci=0;off=0;links=[]
 for index,item in enumerate(items):
  if item[0]=='label':pending.append(item[1]);continue
  n=lengths(item);reserve=0 if item[0]=='exit'else 5
  if off+n+reserve>caves[ci][1]:
   assert caves[ci][1]-off>=5;old=caves[ci][0]+off;ci+=1;assert ci<len(caves),'Insufficient proven padding';links.append((old,caves[ci][0]));off=0
  address=caves[ci][0]+off
  for name in pending:labels[name]=address
  pending=[];assigned.append((address,item,n));off+=n
 callpc=next(a+5 for a,item,n in assigned if item[0]=='call');out=bytearray(b);used=set()
 def write(at,data):
  fileoff=p.get_offset_from_rva(at);assert all(any(start<=at+j<start+size for start,size in caves)for j in range(len(data)));out[fileoff:fileoff+len(data)]=data;used.update(range(at,at+len(data)))
 for address,item,n in assigned:
  kind,value=item
  if kind=='jcc':payload=b'\x0f\x85'+struct.pack('<i',labels[value]-address-6)
  elif kind=='call':payload=b'\xe8'+struct.pack('<i',labels[value]-address-5)
  elif kind=='exit':payload=b'\xe9'+struct.pack('<i',value-address-5)
  else:payload=bytes(ks.asm(f'sub ebx,{callpc}'if kind=='pic'else value,addr=address)[0])
  assert len(payload)==n;write(address,payload)
 for a,target in links:write(a,b'\xe9'+struct.pack('<i',target-a-5))
 struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),labels['entry']);q=pefile.PE(data=out);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum());assert len(out)==len(b)
 dest=O/r['system']/'1394BUS.SYS';dest.parent.mkdir(exist_ok=True);dest.write_bytes(out)
 reports.append({**r,'output':str(dest),'sha256':hashlib.sha256(out).hexdigest(),'init_rva':labels['entry'],'init_bytes':sum(n for a,item,n in assigned),'init_link_jumps':len(links),'padding_bytes_reused':len(used),'padding_caves_used':ci+1,'padding_bytes_available':sum(size for a,size in caves),'binary_size_change':0,'all_modifications_in_previously_unreachable_guard_padding_except_PE_entry_and_checksum':True,'caves':caves,'native_486_original_executed_paths_preserved':True})
 print(r['system'],'padding reused',len(used),'/',sum(size for a,size in caves),'file growth',len(out)-len(b),flush=True)
(O/'build.json').write_text(json.dumps(reports,indent=2))
test=Path(r'C:\Users\user\AppData\Local\Temp\win9x-r6-bswap-tests.py').read_text().replace("O=P/'r6/second-pass/bswap'","O=P/'r6/second-pass/bswap-caves'")
exec(compile(test,'padding-packed-BSWAP-initializer-tests','exec'),globals())
