from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
boot=json.loads((root/'reports/boot-386/capture.json').read_text())
setup=json.loads((root/'reports/setup-386/capture.json').read_text())
gate=json.loads((root/'reports/setup-386/mandatory-cpu-gate.json').read_text())
boottext='\n'.join(s['text'] for s in boot['screens'])
assert 'Windows Me CD-ROM' in boottext and 'Drive R:' in boottext and 'A:\\>' in boottext
assert (root/'vm/boot-386/boot.img').read_bytes()==(root/'Windows Me - DOS boot floppy.img').read_bytes()
disklog=(root/'reports/setup-386/bootlog.txt').read_text()
assert 'W9XSETUP BIN' in disklog and 'SETUP START /NM /IS' in disklog and 'SETUP RETURNED' not in disklog
assert setup['video_mode']=='0x12' and int(setup['cpu']['cr0'],16)&1
assert any(x['GetWinFlags_result']=='0x15' for x in gate['runtime_candidates'])
manifest=json.loads((root/'iso-manifest.json').read_text())
with Path(manifest['source']).open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
assert sha==manifest['sha256']
r={
 'emulator':'86Box 5.2 build 8000','cpu':'AMD Am386DX 40 MHz','board':'ASUS ISA-386C','ram_mb':32,
 'original_iso_unchanged':True,'original_iso_sha256':sha,
 'prepared_floppy_booted':True,'dos_version':'Windows 98 DOS 7.1, version 4.10.2222',
 'cdrom_driver_loaded':True,'cdrom_drive':'R:','me_setup_file_readable':True,
 'command':'R:\\WIN9X\\SETUP.EXE /NM /IS','setup_entered_graphics':True,
 'observed_dialog':'Windows cannot be installed on this computer because the processor is not at least 150 MHz. Click OK to exit Setup.',
 'diagnosis':'W9XSETUP.BIN tests GetWinFlags with mask 0x06 (286/386) at file offset 0x341F. On the 386, resident flags are 0x15, including CPU386. The rejection branch precedes the command-line parser, so /NM is not reached. The error string also describes speed but this rejection tests CPU family.',
 'resident_setup_data_base':'0x91CE0','resident_GetWinFlags':'0x15','reject_branch_file_offset':'0x3424','reject_resource':'0x141',
 'installation_complete':False,'windows_me_booted':False,
 'scope':'Boot floppy and initial installer startup only. No file-copy phase, first reboot or installed Me kernel tested. FPU operation was not verified.',
 'test_processes_stopped':True,
 'evidence':['reports/boot-386/capture.json','reports/setup-386/bootlog.txt','reports/setup-386/capture.json','reports/setup-386/mandatory-cpu-gate.json'],
 'graphics_evidence_limit':'The dialog text was observed in a reconstruction of guest VGA planes. Palette/VRAM-base reconstruction was diagnostic and was not validated as an exact full-screen screenshot.'
}
(root/'reports/boot-test-result.json').write_text(json.dumps(r,indent=2))
p=root/'reports/boot-floppy.json';b=json.loads(p.read_text());b['verified']='Booted in 86Box 5.2 on Am386DX 40 MHz with 32 MB RAM. DOS prompt and CD-ROM driver R: confirmed.';p.write_text(json.dumps(b,indent=2))
p=root/'reports/result.json';b=json.loads(p.read_text());b['inspection']='Static analysis plus 86Box boot and initial setup startup test. Floppy boot succeeded; Me setup rejects 386 before parsing /NM.';b['runtime_report']='reports/boot-test-result.json';b['boot_floppy_status']='Boot-tested in 86Box on an Am386DX 40 MHz with 32 MB RAM; CD-ROM accessible as R:.';p.write_text(json.dumps(b,indent=2))
print(json.dumps({k:r[k] for k in ['prepared_floppy_booted','cdrom_driver_loaded','setup_entered_graphics','installation_complete','windows_me_booted','test_processes_stopped']},indent=2))
