from pathlib import Path
import subprocess,json,struct,re
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6';candidates=set();cfgrefs=0;found=[];unsupported=[];checked=0
paths=subprocess.run(['rg','--files',str(R),'-g','*.img','-g','*.ima','-g','*.raw','-g','*.hdd','-g','*.hdi','-g','*.vhd','-g','*.vhdx','-g','*.vmdk','-g','*.qcow2','-g','86box.cfg'],capture_output=True,text=True).stdout.splitlines()
for name in paths:
 p=Path(name)
 if '\\386-direct-kernel-lab\\r6\\'in name:continue
 if p.name.lower()=='86box.cfg':
  for value in re.findall(r'(?im)^hdd_\d+_fn\s*=\s*(.+)$',p.read_text(errors='replace')):
   v=Path(value.strip().strip('"'));v=v if v.is_absolute()else p.parent/v;cfgrefs+=1
   if v.is_file():candidates.add(v.resolve())
 else:candidates.add(p)
for path in sorted(candidates):
 if path.stat().st_size<50*1024*1024:continue
 checked+=1
 with path.open('rb')as f:
  def at(offset,size):f.seek(offset);return f.read(size)
  head=at(0,512);parts=[]
  if head[510:512]==b'\x55\xaa':
   for n in range(4):
    row=head[446+n*16:462+n*16];kind=row[4];start=struct.unpack_from('<I',row,8)[0]
    if kind in [4,6,0xe,0xb,0xc]:parts.append(start)
   if not parts:parts=[0]
  elif any(x in str(path).lower()for x in ['98se','win98','98 se']):unsupported.append({'path':str(path),'signature':head[:8].hex(),'reason':'No directly readable MBR/FAT boot sector; sparse/compressed containers need another reader'})
  for start in parts:
   try:
    b=at(start*512,512);bps=struct.unpack_from('<H',b,11)[0];spc=b[13];reserved=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf16=struct.unpack_from('<H',b,22)[0];spf=spf16 or struct.unpack_from('<I',b,36)[0];total=struct.unpack_from('<H',b,19)[0]or struct.unpack_from('<I',b,32)[0];assert bps in [512,1024,2048,4096]and spc and not(spc&(spc-1))and reserved and nf in [1,2]and spf and total
    rootbytes=((nr*32+bps-1)//bps)*bps;fatbase=(start*512)+reserved*bps;rootbase=fatbase+nf*spf*bps;data=rootbase+rootbytes;count=(total-reserved-nf*spf-rootbytes//bps)//spc;bits=32 if not spf16 and nr==0 else 16;assert(65525<=count<0xffffff5 if bits==32 else 4085<=count<65525)
    cb=bps*spc;cache={}
    def nextcluster(cluster):
     pos=cluster*(4 if bits==32 else 2);block=pos//4096
     if block not in cache:cache[block]=at(fatbase+block*4096,4096)
     return int.from_bytes(cache[block][pos%4096:pos%4096+(4 if bits==32 else 2)],'little')&(0xfffffff if bits==32 else 0xffff)
    def clusters(first):
     out=[];seen=set()
     while 2<=first<count+2 and first not in seen:
      assert len(out)<100000;seen.add(first);out.append(first);first=nextcluster(first)
     return out
    rootcluster=struct.unpack_from('<I',b,44)[0]if bits==32 else 0
    def directory(first):
     blocks=[(rootbase,nr*32)]if first==0 else[(data+(c-2)*cb,cb)for c in clusters(first)];entries=[]
     for offset,size in blocks:
      blob=at(offset,size)
      for n in range(0,len(blob),32):
       e=blob[n:n+32]
       if not e[0]:return entries
       if e[0]==229 or e[11]==15 or e[11]&8:continue
       stem=e[:8].decode('cp437').rstrip();extension=e[8:11].decode('cp437').rstrip();name=stem+('.'+extension if extension else'');cluster=struct.unpack_from('<H',e,26)[0]|((struct.unpack_from('<H',e,20)[0]<<16)if bits==32 else 0);entries.append({'name':name,'directory':bool(e[11]&16),'cluster':cluster,'size':struct.unpack_from('<I',e,28)[0]})
     return entries
    for windows in directory(rootcluster):
     if not windows['directory']or not windows['name'].startswith('WIN'):continue
     system=next((e for e in directory(windows['cluster'])if e['directory']and e['name']=='SYSTEM'),None)
     if not system:continue
     kernel=next((e for e in directory(system['cluster'])if e['name']=='KERNEL32.DLL'),None)
     if not kernel:continue
     content=b''.join(at(data+(c-2)*cb,cb)for c in clusters(kernel['cluster']))[:kernel['size']];where=content.find(bytes.fromhex('bd04effe00000100'));version=None
     if where>=0:hi,lo=struct.unpack_from('<II',content,where+8);version=[hi>>16,hi&65535,lo>>16,lo&65535]
     found.append({'path':str(path),'FAT_bits':bits,'partition_LBA':start,'Windows_directory':windows['name'],'kernel32_version':version,'SE_candidate':bool(version and version[:2]==[4,10]and 2222 in version[2:])})
   except Exception:continue
report={'large_image_candidates_checked':checked,'HDD_configuration_references_reviewed':cfgrefs,'Windows_volumes':found,'SE_candidates':[r for r in found if r['SE_candidate']],'matching_sparse_containers_not_decoded':unsupported,'read_only':True,'scope':'FAT16/FAT32 primary volumes in raw/fixed images and existing HDD paths referenced by Downloads 86Box configs. No claims for sparse VHD/VMDK/QCOW2 or arbitrary external/cloud folders.'};(O/'SE-volume-search-supplement.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
