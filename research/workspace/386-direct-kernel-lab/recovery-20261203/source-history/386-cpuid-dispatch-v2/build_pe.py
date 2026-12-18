from pathlib import Path
import sys,struct,json,hashlib,csv,collections
ROOT=Path(r'C:\Users\user\Downloads');OUT=ROOT/'386-cpuid-dispatch-v2'
sys.path[:0]=[str(ROOT/'xp486-cpuid/tools/python'),str(ROOT/'nt4-386-audit/tools/python')]
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
KS=Ks(KS_ARCH_X86,KS_MODE_32);MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
SHA=lambda b:hashlib.sha256(b).hexdigest()
def asm(s,at=0):return bytes(KS.asm(s,addr=at)[0])
def jump(at,to):return b'\xe9'+struct.pack('<i',to-at-5)
def guard(at,native,fallback):
 # Native instructions are used on family 4+. Without CPUID, AC distinguishes 386 from 486+.
 s=f'''pushfd;pushad;pushfd;pop eax;mov ecx,eax;xor eax,0x200000;push eax;popfd;
 pushfd;pop eax;push ecx;popfd;xor eax,ecx;test eax,0x200000;jz acprobe;
 xor eax,eax;cpuid;test eax,eax;jz acprobe;mov eax,1;cpuid;and eax,0xf00;cmp eax,0x400;jb low;jmp high;
 acprobe:mov edx,esp;and esp,0xfffffffc;pushfd;pop eax;mov ecx,eax;xor eax,0x40000;push eax;popfd;
 pushfd;pop eax;push ecx;popfd;mov esp,edx;xor eax,ecx;test eax,0x40000;jz low;
 high:popad;popfd;jmp {native};low:popad;popfd;jmp {fallback}'''
 return asm(s,at)
def instructions(data,rva,written):
 out=[];n=0
 for i in MD.disasm(data,rva):
  out.append(i);n+=i.size
  if n>=written:return out,n
 raise AssertionError(('cannot decode entry',hex(rva)))
def relocate(ins,to,continuation,oldrel):
 # Expand short relative branches before computing the internal-address map.
 def branch(i):
  return i.group(capstone.CS_GRP_JUMP)or i.group(capstone.CS_GRP_CALL)
 lens=[]
 for i in ins:
  if branch(i)and i.operands[0].type==capstone.x86.X86_OP_IMM:
   if i.mnemonic in['jmp','call']:lens.append(5)
   elif i.mnemonic.startswith('j')and i.mnemonic not in['jecxz','jcxz']:lens.append(6)
   else:raise AssertionError(('unsupported relative control flow',i.mnemonic))
  else:lens.append(i.size)
 addresses={};cursor=to
 for i,n in zip(ins,lens):addresses[i.address]=cursor;cursor+=n
 blob=b'';newrel=[]
 for i,n in zip(ins,lens):
  dest=addresses[i.address];raw=bytes(i.bytes)
  if branch(i)and i.operands[0].type==capstone.x86.X86_OP_IMM:
   target=i.operands[0].imm;target=addresses.get(target,target)
   if i.mnemonic in['jmp','call']:raw=(b'\xe9'if i.mnemonic=='jmp'else b'\xe8')+struct.pack('<i',target-dest-5)
   else:
    op=bytes(i.bytes);cc=(op[0]&15)if 0x70<=op[0]<=0x7f else op[1]&15
    raw=bytes([15,0x80|cc])+struct.pack('<i',target-dest-6)
  for r in oldrel:
   if i.address<=r<i.address+i.size:
    assert len(raw)==i.size,'Relocation in widened branch';newrel.append(dest+r-i.address)
  assert len(raw)==n;blob+=raw
 return blob+jump(to+len(blob),continuation),newrel

def pe_gate(system,name,original,patched,sites):
 p=pefile.PE(data=original);q=pefile.PE(data=patched);b=bytearray(patched)
 last=max(q.sections,key=lambda s:s.VirtualAddress)
 assert last is max(q.sections,key=lambda s:s.PointerToRawData+s.SizeOfRawData)
 cursor=(len(b)+15)&~15;b.extend(bytes(cursor-len(b)))
 base_raw=last.PointerToRawData;base_rva=last.VirtualAddress
 def here():return base_rva+len(b)-base_raw
 original_reloc={e.rva for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type==3}
 relocs={(e.type,e.rva)for block in getattr(q,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type}
 rows=[]
 for site in sites:
  src=site['rva'];written=max(5,site['written']);off=p.get_offset_from_rva(src)
  ins,length=instructions(original[off:off+written+16],src,written)
  at=here();nr=at+128
  native,newrel=relocate(ins,nr,src+length,original_reloc)
  fallback=site.get('fallback')
  if fallback is None:
   qi=next(MD.disasm(q.get_data(src,16),src))
   if qi.mnemonic=='jmp'and qi.operands[0].type==capstone.x86.X86_OP_IMM:fallback=qi.operands[0].imm;fc=b''
   else:
    fi,fl=instructions(q.get_data(src,length+16),src,length);assert fl==length
    fallback=nr+len(native);fc,fr=relocate(fi,fallback,src+length,{e.rva for block in getattr(q,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type==3});newrel+=fr
  else:fc=b''
  code=guard(at,nr,fallback);assert len(code)<=128
  blob=code.ljust(128,b'\x90')+native+fc
  b.extend(blob);b.extend(bytes(-len(b)%16))
  outoff=q.get_offset_from_rva(src);b[outoff:outoff+length]=jump(src,at).ljust(length,b'\x90')
  relocs={t for t in relocs if not(src<=t[1]<src+length)};relocs|={(3,r)for r in newrel}
  rows.append({'entry_rva':src,'guard_rva':at,'native_rva':nr,'fallback_rva':fallback,'resume_rva':src+length,'original_span':original[off:off+length].hex(),'guard_hex':code.hex(),'native_hex':native.hex(),'fallback_copy_hex':fc.hex(),'original_instructions':len(ins)})
 # Relocations are rebuilt in appended space, including relocated native
 # absolute operands; existing live fallback relocations remain intact.
 pages=collections.defaultdict(list)
 for typ,r in sorted(relocs):pages[r&~4095].append((typ<<12)|(r&4095))
 reloc_rva=here();relocdata=b''
 for page,items in sorted(pages.items()):
  if len(items)&1:items.append(0)
  relocdata+=struct.pack('<II',page,8+2*len(items))+struct.pack('<'+'H'*len(items),*items)
 b.extend(relocdata);alignment=q.OPTIONAL_HEADER.FileAlignment;b.extend(bytes(-len(b)%alignment))
 section_size=len(b)-last.PointerToRawData
 struct.pack_into('<I',b,last.get_file_offset()+8,section_size);struct.pack_into('<I',b,last.get_file_offset()+16,section_size)
 struct.pack_into('<I',b,last.get_file_offset()+36,(last.Characteristics|0x60000000)&~0x02000000)
 newend=last.VirtualAddress+section_size;sa=q.OPTIONAL_HEADER.SectionAlignment
 struct.pack_into('<I',b,q.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),(newend+sa-1)//sa*sa)
 dd=q.OPTIONAL_HEADER.DATA_DIRECTORY[5];struct.pack_into('<II',b,dd.get_file_offset(),reloc_rva,len(relocdata))
 qq=pefile.PE(data=bytes(b));struct.pack_into('<I',b,qq.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),qq.generate_checksum())
 dest=OUT/system/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 record={'system':system,'file':name,'format':'PE','original_sha256':SHA(original),'fallback_sha256':SHA(patched),'output_sha256':SHA(b),'output':str(dest),'original_bytes':len(original),'fallback_bytes':len(patched),'output_bytes':len(b),'sites':rows,'original_image_base':p.OPTIONAL_HEADER.ImageBase}
 return record

def build_pe():
 records=[];se=ROOT/'win98se-386-audit';sr=se/'reports/se-msxml-load-error'
 for row in json.loads((se/'reports/se-runtime-complete-audit/runtime-patch-manifest.json').read_text()):
  old=(se/'reports/se-runtime-complete-audit/original'/row['file']).read_bytes();assert SHA(old)==row['source_sha256']
  new=Path(row['patched_file']).read_bytes();assert SHA(new)==row['patched_sha256']
  sites=[{'rva':int(x['entry_rva'],0),'written':int(x['size'],0)}for x in row['patches']]
  records.append(pe_gate('98se',Path(row['file']).name,old,new,sites))
 for name,sites in [('MSXML',[{'rva':0x194b,'written':5},{'rva':0x13d5,'written':5}]),('MSJAVA',[{'rva':0x1448,'written':18}])]:
  records.append(pe_gate('98se',name+'.DLL',(sr/(name+'.DLL')).read_bytes(),(sr/'runtime-patch'/(name+'-386.DLL')).read_bytes(),sites))
 inventory=json.loads((ROOT/'386-windows-patch-documentation/instruction-inventory.json').read_text())['sites'];mr=ROOT/'winme-386-audit/reports/install-386-v2/boot-failure';rp=mr/'runtime-patch'
 originals={'KERNEL32.DLL':mr/'installed/WINDOWS/SYSTEM/KERNEL32.DLL','SHLWAPI.DLL':mr/'hardware-protection-live/installed/WINDOWS/SYSTEM/SHLWAPI.DLL','TCPIP.SYS':mr/'hardware-protection-live/installed/WINDOWS/SYSTEM32/DRIVERS/TCPIP.SYS','MSXML.DLL':mr/'java-stage70/installed/WINDOWS/SYSTEM/MSXML.DLL','MSDART32.DLL':mr/'regsvr32-msdart-live/installed/WINDOWS/SYSTEM/MSDART32.DLL','ODBC32.DLL':mr/'regsvr32-odbc-live/installed/WINDOWS/SYSTEM/ODBC32.DLL','SQLOLEDB.DLL':mr/'regsvr32-sqloledb-live/installed/WINDOWS/SYSTEM/SQLOLEDB.DLL','MTXDM.DLL':mr/'regsvr32-mtxdm-live/installed/WINDOWS/SYSTEM/MTXDM.DLL','MSJAVA.DLL':mr/'java-stage70/installed/WINDOWS/SYSTEM/MSJAVA.DLL','MSOERT2.DLL':mr/'java-stage70/installed/WINDOWS/SYSTEM/MSOERT2.DLL'}
 finals={n:rp/(n.rsplit('.',1)[0]+'-386.'+n.rsplit('.',1)[1])for n in originals};finals['TCPIP.SYS']=rp/'TCPIP-386-atomics.SYS';finals['MSOERT2.DLL']=rp/'MSOERT2-page-boundary.DLL'
 for name,path in originals.items():
  selected=[s for s in inventory if s['module']==name];assert selected,name
  usable=False
  if path.exists():
   try:
    pp=pefile.PE(data=path.read_bytes());usable=all(pp.get_data(int(s['entry_location'],0),s['entry_overwrite_bytes']).hex()==s['entry_original_bytes']for s in selected)
   except pefile.PEFormatError:pass
  if not usable:
   # Source paths are grounded by the recorded original SHA and exact entry
   # bytes below; find only matching module names in this project's records.
   candidates=[p for p in mr.rglob(name)if 'runtime-patch'not in p.parts]
   matching=[]
   for candidate in candidates:
    try:
     raw=candidate.read_bytes();p=pefile.PE(data=raw)
     if all(p.get_data(int(s['entry_location'],0),s['entry_overwrite_bytes']).hex()==s['entry_original_bytes']for s in inventory if s['module']==name):matching.append(candidate)
    except (OSError,pefile.PEFormatError):pass
   assert matching,('Missing original',name,str(path));path=matching[0]
  old=path.read_bytes();p=pefile.PE(data=old)
  for s in selected:assert p.get_data(int(s['entry_location'],0),s['entry_overwrite_bytes']).hex()==s['entry_original_bytes'],(name,s)
  sites=[{'rva':int(s['entry_location'],0),'written':s['entry_overwrite_bytes']}for s in selected]
  records.append(pe_gate('me',name,old,finals[name].read_bytes(),sites))
 (OUT/'PE-build.json').write_text(json.dumps(records,indent=2));print('Built',len(records),'PE files;',sum(len(r['sites'])for r in records),'gated entries',flush=True)
if __name__=='__main__':build_pe()
