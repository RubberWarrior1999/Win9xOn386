"""Read public setup INF commands for the XML Java package, without user data."""
from pathlib import Path
import sys,struct,json
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
rows=[]
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb') as f:
 _,_,directory=locate(f,('WINDOWS','INF'));names=[]
 for at in range(0,len(directory),32):
  entry=directory[at:at+32]
  if not entry[0]:break
  if entry[0]==229 or entry[11]==15 or entry[11]&16:continue
  name=entry[:8].decode('cp437').strip();ext=entry[8:11].decode('cp437').strip()
  if ext=='INF':names.append(name+'.'+ext)
 for name in names:
  data=locate(f,('WINDOWS','INF',name))[0]
  # Setup INF files are distribution files; retain only Java package commands.
  text=data.decode('cp1252',errors='replace')
  if any(term in text.lower() for term in ['xmldso4.cab','dajava.cab','iejava.cab']):
   matching=[line for line in text.splitlines() if any(term in line.lower() for term in ['xmldso4.cab','dajava.cab','iejava.cab','javapkgmgr_install'])]
   rows.append({'INF':name,'public_setup_commands':matching})
(O/'java-setup-tasks.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
