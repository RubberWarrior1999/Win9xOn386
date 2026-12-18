from pathlib import Path
import json,hashlib,struct
root=Path(__file__).resolve().parent
manifest=json.loads((root/'iso-manifest.json').read_text())
with Path(manifest['source']).open('rb') as f:current=hashlib.file_digest(f,'sha256').hexdigest()
assert current==manifest['sha256']
d=(root/'original/WIN9X/W9XSETUP.BIN').read_bytes()
assert d[0x3849:0x384f]==bytes.fromhex('c706e60b0000')
assert d[0x3435:0x343c]==bytes.fromhex('833ee60b007408')
k=(root/'expanded/KRNL386.EXE').read_bytes();k98=(root.parent/'win98se-386-audit/expanded/KRNL386.EXE').read_bytes()
assert k==k98
r={
 'iso':manifest['source'],'iso_sha256':current,'original_iso_unchanged':True,
 'inspection':'Static analysis only. No successful Windows Me installation or boot on a 386 has been demonstrated.',
 'findings':[
  {'finding':'This ISO has no El Torito boot catalog. A DOS startup floppy with CD-ROM support is needed.','evidence':'pycdlib inspection of ISO'},
  {'finding':'The setup executable is WIN9X/W9XSETUP.BIN, not the W98SETUP.BIN used by 98 SE. Its offsets differ; do not apply the previous patch to it.','evidence':'ISO manifest and NE disassembly'},
  {'finding':'SETUPTIP.TXT advertises a 150 MHz CPU and 32 MB RAM.','evidence':'original/SETUPTIP.TXT lines 34-36'},
  {'finding':'Parsing /NM clears data word 0xBE6. The caller skips the optional hardware check when this word is zero. That check displays resource 0x141 for the speed rejection.','evidence':{'parse_write_file_offset':'0x3849','call_guard_file_offset':'0x3435','hardware_check_segment':'2:4888','speed_message_push_offset':'0x597D'}},
  {'finding':'The mini KRNL386.EXE from MINI.CAB is byte-for-byte identical to the Win98 SE mini kernel. This says nothing about the installed kernel.','sha256':hashlib.sha256(k).hexdigest()},
  {'finding':'Installed KERNEL32.DLL contains XADD/CMPXCHG variants and separate VMM service variants. Its initial indirect targets point to the latter. Presence of a 486 opcode alone does not prove it is executed on a 386.','initial_targets':['0xBFF64326','0xBFF6434D','0xBFF643B6','0xBFF64389'],'evidence':'reports/cpu-check-trace.txt and reports/installed-kernel32.dll.asm.txt'},
  {'finding':'VMM32.VXD has a W3 combined-driver header at file offset 0xD000. Its embedded drivers and runtime paths require further analysis. Linear DOS disassembly of this whole file is not valid evidence of CPU compatibility.'}
 ],
 'prepared_boot_floppy':str(root/'Windows Me - DOS boot floppy.img'),
 'boot_floppy_status':'Prepared from the user Win98 SE boot image; FAT files checked. Not boot-tested.',
 'setup_command':'R:\\WIN9X\\SETUP.EXE /NM /IS',
 'remaining':['Locate or reproduce the mandatory 386 rejection on a working test VM.','Audit the installed VMM and any actually executed unsupported instructions.','Verify setup startup, file copy, first reboot and usable desktop separately.']
}
(root/'reports/result.json').write_text(json.dumps(r,indent=2,ensure_ascii=False))
print('ISO original intacto; informe guardado; no se afirma compatibilidad con 386.')
