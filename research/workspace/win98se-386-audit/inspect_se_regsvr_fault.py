"""Correlate saved exception candidates with distribution DLL identities."""
from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error/regsvr32';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
from fat_file import locate
import pefile,capstone
capture=R/'reports/se-msxml-load-error/exceptions/pid-29184/20261006-195554'
faults=json.loads((capture/'records.json').read_text());pcs=[int(x['pc'],16)for x in faults]
rows=[];checked=0;cs=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb')as f:
 def walk(path,depth=0):
  global checked
  try:directory=locate(f,path)[2]
  except AssertionError:return
  for at in range(0,len(directory),32):
   e=directory[at:at+32]
   if not e[0]:break
   if e[0]==229 or e[11]==15:continue
   stem=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip();name=stem+('.'+ext if ext else '')
   if stem in ['.','..']:continue
   if e[11]&16:
    if depth<5:walk(path+(name,),depth+1)
    continue
   if ext not in ['DLL','EXE','AX']:continue
   b=locate(f,path+(name,))[0]
   try:p=pefile.PE(data=b,fast_load=True)
   except pefile.PEFormatError:continue
   checked+=1;base=p.OPTIONAL_HEADER.ImageBase
   for pc in pcs:
    if not base<=pc<base+p.OPTIONAL_HEADER.SizeOfImage:continue
    rva=pc-base;off=p.get_offset_from_rva(rva);code=list(cs.disasm(b[off:off+40],pc))
    (O/name).write_bytes(b)
    rows.append({'file':'/'.join(path+(name,)),'image_base':hex(base),'pc':hex(pc),'rva':hex(rva),'file_offset':hex(off),'sha256':hashlib.sha256(b).hexdigest(),'code':[{'VA':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for i in code],'scope':'Preferred-image range match; actual mapping and UI details must corroborate'})
 walk(('WINDOWS','SYSTEM'))
 walk(('PROGRA~1','COMMON~1','SYSTEM'))
report={'saved_exception_candidates':faults,'PE_files_checked':checked,'preferred_range_matches':rows,'verified_fault_module':False}
(O/'module-candidates.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
