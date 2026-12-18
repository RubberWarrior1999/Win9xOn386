"""Read the own test FAT16 volume and redact product-key lines in logs."""
from pathlib import Path
import sys,re,struct,json
root=Path(__file__).resolve().parent;label=sys.argv[1];assert re.fullmatch('[a-z0-9-]+',label)
out=root/'reports'/label
with (root/'vm'/label/'disk.img').open('rb') as f:
 m=f.read(512);start=struct.unpack_from('<I',m,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0];total=struct.unpack_from('<H',b,19)[0] or struct.unpack_from('<I',b,32)[0]
 rsec=start+res+nf*spf;dsec=rsec+(nr*32+bps-1)//bps;count=(start+total-dsec)//spc
 f.seek((start+res)*bps);fat=f.read(spf*bps)
 def chain(cluster,limit=4*1024**2):
  data=bytearray();seen=set()
  while 2<=cluster<count+2 and cluster not in seen and len(data)<limit:
   seen.add(cluster);f.seek((dsec+(cluster-2)*spc)*bps);data+=f.read(spc*bps);cluster=struct.unpack_from('<H',fat,cluster*2)[0]
  return data
 def entries(data):
  ret=[]
  for off in range(0,len(data),32):
   e=data[off:off+32]
   if len(e)<32 or not e[0]:break
   if e[0]==229 or e[11]==15 or e[11]&8:continue
   n=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip()
   ret.append({'name':n+('.'+ext if ext else ''),'attr':e[11],'cluster':struct.unpack_from('<H',e,26)[0],'size':struct.unpack_from('<I',e,28)[0]})
  return ret
 f.seek(rsec*bps);dirs={'/':entries(f.read(nr*32))}
 for e in dirs['/']:
  if e['name'] in ['WINDOWS','WININST0.400'] and e['attr']&16:dirs['/'+e['name']]=entries(chain(e['cluster']))
 logs={}
 for directory,listing in dirs.items():
  for e in listing:
   if e['name'] not in ['SETUPLOG.TXT','SETUPLOG.OLD','DETLOG.TXT','DETCRASH.LOG','SUHDLOG.DAT','BOOTLOG.TXT']:continue
   text=bytes(chain(e['cluster']))[:e['size']].decode('cp437',errors='replace')
   text=re.sub(r'[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}','[PRODUCT KEY REDACTED]',text,flags=re.I)
   text='\n'.join('[PRODUCT KEY LINE REDACTED]' if re.search(r'product\s*key|productkey',s,re.I) else s for s in text.splitlines())
   logs[directory+'/'+e['name']]=text[-12000:]
 free=sum(struct.unpack_from('<H',fat,i*2)[0]==0 for i in range(2,count+2))*bps*spc
 result={'label':label,'read_only':True,'free_bytes':free,'vbr_initial_placeholder':b[62:64]==b'\xfa\xf4','directory_counts':{k:len(v) for k,v in dirs.items()},'directories':dirs,'logs':logs}
 (out/'install-disk-state.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({k:result[k] for k in ['free_bytes','vbr_initial_placeholder','directory_counts']},indent=2))
 for name,text in logs.items():print(name+'\n'+'\n'.join(text.splitlines()[-20:]))
