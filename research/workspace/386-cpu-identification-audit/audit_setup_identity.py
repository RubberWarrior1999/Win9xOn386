"""Audit ISO setup answer files and boot media without logging keys or names."""
from pathlib import Path
import sys,hashlib,json,io,re,struct
R=Path(__file__).resolve().parent;H=R.parent;sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
sys.path.insert(0,str(H/'win98se-386-audit'));from fat_image import FATImage
out=R/'setup-identity';out.mkdir(exist_ok=True)
def identity(data):
 text=data.decode('cp1252',errors='replace');section='';s={};has_section=False;product=False
 for line in text.splitlines():
  line=line.strip()
  if not line or line.startswith(';'):continue
  if line.startswith('[') and ']' in line:
   section=line[1:line.index(']')].lower();has_section|=section=='nameandorg';continue
  if '=' not in line:continue
  key,value=line.split('=',1);key=key.strip().lower();value=value.split(';')[0].strip()
  if section=='nameandorg' and key in ('name','org','display'):s[key]=value
  if section=='setup' and key=='productkey':product=True
 return {'NameAndOrg_section':has_section,'name_present':bool(s.get('name','').strip().strip('"')),'organization_present':bool(s.get('org','').strip().strip('"')),'Display':s.get('display'),'contains_386_Test':b'386 Test' in data,'contains_Org_Lab':b'Org="Lab"' in data,'product_key_present':product}
media=[('98fe','Windows 98 FE - 386 automatic CPU detection.iso','WIN98'),('98se-v1','Windows 98 SE - 386 automatic CPU detection.iso','WIN98'),('98se','Windows 98 SE - 386 automatic CPU detection v2.iso','WIN98'),('me','Windows Me - 386 automatic CPU detection.iso','WIN9X')];reports=[]
for system,name,setupdir in media:
 path=H/name;c=pycdlib.PyCdlib();c.open(str(path));answers=[]
 for parent,dirs,files in c.walk(iso_path='/'):
  for fn in files:
   if fn.split(';')[0].lower()=='msbatch.inf':
    p=parent.rstrip('/')+'/'+fn;fp=io.BytesIO();c.get_file_from_iso_fp(fp,iso_path=p);answers.append({'path':p,'in_Setup_directory':parent.upper()=='/'+setupdir,'identity':identity(fp.getvalue())})
 # Scan all ISO bytes for literal prefill strings (including UTF-16LE).
 needles=[b'386 Test',b'Name="386 Test"',b'Org="Lab"','386 Test'.encode('utf-16le'),'Org="Lab"'.encode('utf-16le')];hits=[0]*len(needles);previous=b''
 with path.open('rb') as f:
  while chunk:=f.read(4*1024**2):
   data=previous+chunk
   for i,n in enumerate(needles):hits[i]+=data.count(n)
   previous=data[-64:]
 boot=None
 if c.eltorito_boot_catalog:
  e=c.eltorito_boot_catalog.initial_entry
  with path.open('rb') as f:f.seek(e.load_rba*2048);raw=f.read(1474560)
  floppy=FATImage(raw);listed=dict(floppy.files());boot={'files':sorted(listed),'MSBATCH':identity(floppy.read('MSBATCH.INF')) if 'MSBATCH.INF' in listed else None}
  if 'AUTOEXEC.BAT' in listed:
   auto=floppy.read('AUTOEXEC.BAT').lower();boot['AUTOEXEC_references_MSBATCH']=b'msbatch.inf' in auto;boot['AUTOEXEC_contains_test_name']=b'386 test' in auto
 c.close()
 with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 reports.append({'system':system,'ISO':str(path),'sha256':h,'answer_files':answers,'literal_prefill_matches':hits,'El_Torito_boot':boot})
boots=[]
for system,p in [('98fe',H/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/boot.img'),('98se',H/'win98se-386-audit/vm70/Windows 98 SE - 386 - automatic detection/boot.img'),('me',H/'winme-386-audit/vm70/Me - 386 - boot diagnosis/boot.img')]:
 floppy=FATImage(p.read_bytes());names=dict(floppy.files());boots.append({'system':system,'boot_image':str(p),'MSBATCH':identity(floppy.read('MSBATCH.INF')) if 'MSBATCH.INF' in names else None,'AUTOEXEC_references_MSBATCH':b'msbatch.inf' in floppy.read('AUTOEXEC.BAT').lower()})
report={'ISOs':reports,'VM_boot_media':boots,'privacy':'No product keys or unrelated answer-file values recorded.'};(out/'identity-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
