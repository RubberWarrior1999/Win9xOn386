from pathlib import Path
import sys,subprocess,struct,json
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');ns={};exec((T/'win9x-r6-fat.py').read_text(),ns);Fat16=ns['Fat16'];results=[];checked=0
p=subprocess.run(['rg','--files',str(R),'-g','*.img','-g','*.ima','-g','*.hdi'],capture_output=True,text=True)
for name in p.stdout.splitlines():
 f=Path(name)
 if '\\386-direct-kernel-lab\\r6\\'in name or f.stat().st_size<50*1024*1024:continue
 checked+=1;fat=None
 try:
  fat=Fat16(f);directories=[x['name']for x in fat.directory()if x['attr']&16 and not x['name'].startswith('.')]
  for directory in directories:
   if directory not in ['WINDOWS','WIN98','WINME','WIN95','WINNT']:continue
   data=fat.read(directory+'/SYSTEM/KERNEL32.DLL')
   if not data:continue
   at=data.find(bytes.fromhex('bd04effe00000100'));version=None
   if at>=0:
    hi,lo=struct.unpack_from('<II',data,at+8);version=[hi>>16,hi&65535,lo>>16,lo&65535]
   results.append({'path':str(f),'bytes':f.stat().st_size,'directory':directory,'kernel32_version':version,'SE_candidate':bool(version and version[:2]==[4,10] and 2222 in version[2:])})
 except Exception:pass
 finally:
  if fat:fat.close()
report={'large_raw_images_checked':checked,'FAT16_Windows_installations_found':results,'limits':'Read-only check of large .img/.ima/.hdi files in Downloads, excluding our R6 clones. FAT32/VHD/VMDK/compressed containers require separate readers; no absence claim for inaccessible external drives.'}
(R/'386-direct-kernel-lab/r6/SE-disk-search.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
