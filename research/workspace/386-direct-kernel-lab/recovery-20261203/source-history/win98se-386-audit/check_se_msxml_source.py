from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;H=R.parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(H/'386-cpu-identification-audit/iso-update'));from microsoft_fdi import extract
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pefile,capstone
r=extract(R/'original/WIN98/WIN98_38.CAB',O/'source',['msxml.dll']);assert r['Microsoft_FDICopy_success'] and len(r['extracted'])==1
old=(O/'source/msxml.dll').read_bytes();installed=(O/'MSXML.DLL').read_bytes();assert old==installed
pe=pefile.PE(data=installed);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
def show(pe,b,start,n):
 off=pe.get_offset_from_rva(start);return [{'VA':hex(i.address),'RVA':hex(i.address-pe.OPTIONAL_HEADER.ImageBase),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in md.disasm(b[off:off+n],pe.OPTIONAL_HEADER.ImageBase+start)]
snippets=[{'area':label,'code':show(pe,installed,at,n)}for label,at,n in [('XADD helper',0x13d5,35),('CMPXCHG helper',0x194b,35),('DllMain CRT entry',pe.OPTIONAL_HEADER.AddressOfEntryPoint,180)]]
k=(O/'KERNEL32.DLL').read_bytes();kp=pefile.PE(data=k)
for e in kp.DIRECTORY_ENTRY_EXPORT.symbols:
 if e.name in (b'InterlockedCompareExchange',b'InterlockedExchangeAdd',b'InterlockedIncrement',b'InterlockedDecrement'):
  snippets.append({'area':'SE KERNEL32!'+e.name.decode(),'code':show(kp,k,e.address,60)})
report={'MSXML_installed_byte_identical_to_original_CAB':True,'original_sha256':hashlib.sha256(old).hexdigest(),'size':len(old),'source_CAB':str(R/'original/WIN98/WIN98_38.CAB'),'snippets':snippets};(O/'source-and-code.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
