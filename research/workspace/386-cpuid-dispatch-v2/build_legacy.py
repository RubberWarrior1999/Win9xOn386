from pathlib import Path
import sys,struct,json,hashlib
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2'
sys.path[:0]=[str(O),str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')]
from build_pe import guard,relocate,instructions,jump,SHA
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
K=Ks(KS_ARCH_X86,KS_MODE_16)
def j16(at,to):return b'\xe9'+struct.pack('<H',(to-at-3)&65535)
def g16(at,native,fallback):
 s=f'''pushfd;pushad;pushfd;pop eax;mov ecx,eax;xor eax,0x200000;push eax;popfd;
 pushfd;pop eax;push ecx;popfd;xor eax,ecx;test eax,0x200000;jz acprobe;
 xor eax,eax;cpuid;test eax,eax;jz acprobe;mov eax,1;cpuid;and eax,0xf00;cmp eax,0x400;jb low;jmp high;
 acprobe:mov edx,esp;and esp,0xfffffffc;pushfd;pop eax;mov ecx,eax;xor eax,0x40000;push eax;popfd;
 pushfd;pop eax;push ecx;popfd;mov esp,edx;xor eax,ecx;test eax,0x40000;jz low;
 high:popad;popfd;jmp {native};low:popad;popfd;jmp {fallback}'''
 return bytes(K.asm(s,addr=at)[0])
def ne_gate(system,name,old,new,entries,installer=False):
 b=bytearray(new);ne=struct.unpack_from('<I',b,60)[0];assert b[ne:ne+2]==b'NE'
 table=ne+struct.unpack_from('<H',b,ne+0x22)[0];shift=struct.unpack_from('<H',b,ne+0x32)[0]
 chosen=None
 for i in range(struct.unpack_from('<H',b,ne+0x1c)[0]):
  rec=table+i*8;off,size,flags,alloc=struct.unpack_from('<4H',b,rec);off<<=shift;size=size or 65536
  if all(off<=x<off+size for x,n in entries):chosen=(rec,off,size,flags,alloc,i+1);break
 assert chosen,(system,name,'entries not in same code segment')
 rec,off,size,flags,alloc,seg=chosen;assert not flags&1
 assert size<65000
 code=bytearray(new[off:off+size]);reloc=b''
 if flags&0x100:
  count=struct.unpack_from('<H',new,off+size)[0];reloc=new[off+size:off+size+2+count*8];assert len(reloc)==2+count*8
 rows=[]
 for physical,length in entries:
  src=physical-off;at=(len(code)+15)&~15;code.extend(bytes(at-len(code)));native=at+224;fallback=native+32
  legacy_address=None
  if installer:
   legacy_address=struct.unpack_from('<H',old,physical+2)[0]
   # A 286 must reach the stock rejection path without a 386 instruction.
   pre=b'\x9c\xf6\x06'+struct.pack('<H',legacy_address)+b'\x02\x74\x04\x9d'+j16(at+9,native)+b'\x9d'
   assert len(pre)==13;gc=pre+g16(at+13,native,fallback)
  else:gc=g16(at,native,fallback)
  assert len(gc)<=224
  def stolen(binary,dest):
   v=binary[physical:physical+length]
   if v[:2]==b'\x0f\x84':target=(src+4+struct.unpack_from('<h',v,2)[0])&65535;v=b'\x0f\x84'+struct.pack('<H',(target-dest-4)&65535)
   return v+j16(dest+len(v),src+length)
  nc=stolen(old,native);fc=stolen(new,fallback)
  code.extend(gc.ljust(224,b'\x90')+nc.ljust(32,b'\x90')+fc)
  code[src:src+length]=j16(src,at).ljust(length,b'\x90')
  rows.append({'entry_rva':src,'guard_rva':at,'native_rva':native,'fallback_rva':fallback,'guard_hex':gc.hex(),'native_hex':nc.hex(),'fallback_copy_hex':fc.hex(),'resume_rva':src+length,'segment':seg,'format':'NE16','legacy_flag_address':legacy_address})
 assert len(code)<65536
 align=1<<shift;location=(len(b)+align-1)//align*align;b.extend(bytes(location-len(b)))
 b.extend(code);b.extend(reloc)
 struct.pack_into('<4H',b,rec,location>>shift,len(code),flags,0 if not alloc else max(alloc,len(code)))
 dest=O/system/name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
 return {'system':system,'file':name,'format':'NE16','original_sha256':SHA(old),'fallback_sha256':SHA(new),'output_sha256':SHA(b),'output':str(dest),'original_bytes':len(old),'output_bytes':len(b),'sites':rows,'segment_index_preserved':seg,'original_relocation_table_preserved':True,'native_semantics_family_4_plus':True}
def build_ne():
 rows=[]
 for system,folder,setup,imm,patched in [('98fe','win98fe-386-audit','W98SETUP.BIN',0x2e77,'experimental'),('98se','win98se-386-audit','W98SETUP.BIN',0x2e6e,'cpu-detection/patched'),('me','winme-386-audit','W9XSETUP.BIN',0x3423,'experimental')]:
  base=R/folder;old=(base/'original'/('WIN9X'if system=='me'else'WIN98')/setup).read_bytes();new=(base/patched/setup).read_bytes()
  assert old[imm]==6 and new[imm]==2 and old[imm-4:imm-2]==b'\xf6\x06'
  rows.append(ne_gate(system,setup,old,new,[(imm-4,5)],True))
 configs=[('98fe',R/'386-cpu-identification-audit/98fe/automatic-family-patch/SYSDM-before.CPL',R/'386-cpu-identification-audit/98fe/automatic-family-patch/SYSDM-automatic-family.CPL',[(0x1050+0x1148,4),(0x1050+0x14a6,4)]),('98se',R/'win98se-386-audit/cpu-detection/original/sysdm.cpl',R/'win98se-386-audit/cpu-detection/patched/SYSDM.CPL',[(0x1080+0x1173,4),(0x1080+0x153e,4)]),('me',R/'386-cpu-identification-audit/me/post-ac-diagnostics/installed/WINDOWS/SYSTEM/SYSDM.CPL',R/'386-cpu-identification-audit/me/post-ac-diagnostics/SYSDM-real-family.CPL',[])]
 for system,oldpath,newpath,entries in configs:
  if system=='me':
   candidates=list(newpath.parent.glob('*.CPL'));newpath=next(p for p in candidates if p.name!='SYSDM-before.CPL'and p.read_bytes()!=oldpath.read_bytes())
   a=oldpath.read_bytes();b=newpath.read_bytes();diff=[i for i,(x,y)in enumerate(zip(a,b))if x!=y];assert len(diff)==2;entries=[(min(diff)-2,4)]
  rows.append(ne_gate(system,'SYSDM.CPL',oldpath.read_bytes(),newpath.read_bytes(),entries))
 (O/'NE-build.json').write_text(json.dumps(rows,indent=2));print('Built NE',len(rows),flush=True)

def build_vmm():
 rp=R/'winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch'
 original=(rp/'VMM32-original-W3.VXD').read_bytes();patched=(rp/'VMM32-386-inline-W3.VXD').read_bytes();b=bytearray(patched)
 wz=struct.unpack_from('<I',b,60)[0];assert b[wz:wz+2]==b'W3';n=struct.unpack_from('<H',b,wz+4)[0]
 components={bytes(b[wz+16+i*16:wz+24+i*16]).strip().decode():struct.unpack_from('<I',b,wz+24+i*16)[0]for i in range(n)}
 specs=json.loads((R/'386-windows-patch-documentation/instruction-inventory.json').read_text())['sites'];rows=[]
 for module,objid,stages in [('VMM',17,{'VMM'}),('NTKERN',0,{'NTKERN helpers','NTKERN inline'})]:
  le=components[module];u=lambda p:struct.unpack_from('<I',b,le+p)[0];obj=le+u(0x40)+objid*24
  size,base,flags,page,np,_=struct.unpack_from('<6I',b,obj);assert np>0
  def fileat(v):
   pp=le+u(0x48)+(page-1+v//4096)*4;physical=int.from_bytes(b[pp:pp+3],'big');assert b[pp+3]==0
   return u(0x80)+(physical-1)*4096+v%4096
  def read(data,start,length):return bytes(data[fileat(v)]for v in range(start,start+length))
  def write(start,data):
   for i,v in enumerate(data):b[fileat(start+i)]=v
  cursor=(size+15)&~15
  for site in specs:
   if site['stage']not in stages:continue
   src=int(site['entry_location'],0);assert read(original,src,site['entry_overwrite_bytes']).hex()==site['entry_original_bytes']
   ins,length=instructions(read(original,src,32),src,max(5,site['entry_overwrite_bytes']))
   at=cursor;native=at+128
   nc,rels=relocate(ins,native,src+length,set());assert not rels
   oldins=next(__import__('build_pe').MD.disasm(read(patched,src,8),src));assert oldins.mnemonic=='jmp'
   fallback=oldins.operands[0].imm;gc=guard(at,native,fallback);stub=gc.ljust(128,b'\x90')+nc
   assert read(b,at,len(stub))==bytes(len(stub));assert at+len(stub)<=np*4096
   write(at,stub);write(src,jump(src,at).ljust(length,b'\x90'));cursor=(at+len(stub)+15)&~15
   rows.append({'entry_rva':src,'guard_rva':at,'native_rva':native,'fallback_rva':fallback,'guard_hex':gc.hex(),'native_hex':nc.hex(),'resume_rva':src+length,'component':module,'original_image_base':0x100000})
  struct.pack_into('<I',b,obj,cursor)
 ac=(R/'386-cpu-identification-audit/me/ac-detection-patch/VMM32-ac-detection.VXD').read_bytes();assert ac[:2]==b'MZ'
 # DOS loader and protected-mode container are separate: preserve the real
 # AC-based processor detection already tested in the previous revision.
 assert struct.unpack_from('<I',b,60)[0]==struct.unpack_from('<I',ac,60)[0]==0xd000
 b[:0xd000]=ac[:0xd000]
 dest=O/'me/VMM32-W3.VXD';dest.write_bytes(b)
 report={'system':'me','file':'VMM32.VXD','format':'W3/LE32','output':str(dest),'output_sha256':SHA(b),'sites':rows,'original_image_base':0x100000,'real_AC_detection_retained':True,'existing_LE_page_count_unchanged':True,'container_members_not_repacked':True}
 (O/'VMM-build.json').write_text(json.dumps([report],indent=2));print('Built VMM',len(rows),'guards',flush=True)
if __name__=='__main__':build_ne();build_vmm()
