"""New independent 386 disk; never modifies the FE, Me or old SE guests."""
from pathlib import Path
import json,shutil,zipfile,hashlib,uuid,sys
R=Path(__file__).resolve().parent;H=R.parent;V=R/'vm70/Windows 98 SE - 386 - automatic detection';E=R/'emulator70'
assert not V.exists() and not E.exists(),'Preserve existing VM'
sys.path.insert(0,str(R))
source=(R/'prepare_vm.py').read_text().replace("vm=root/'vm/original'","vm=root/'vm70/Windows 98 SE - 386 - automatic detection'").replace("app=root/'emulator'","app=root/'emulator70'")
exec(compile(source,'new SE VM disk preparation','exec'),{'__file__':str(R/'prepare_vm.py')})
archive=H/'server2003-sp2-audit/emulator/86Box70-b10294/86Box-Windows-64-b10294.zip'
assert hashlib.file_digest(archive.open('rb'),'sha256').hexdigest()=='31fab7c1b1dcf50431cb34a40a1891095bbd362deb15fa629f9946f72df4fe25'
with zipfile.ZipFile(archive) as z:
 for filename in ['86Box.exe','discord_game_sdk.dll','gsdll64.dll','libaaruformat.dll','mdsx.dll']:
  names=[s for s in z.namelist() if Path(s).name==filename];assert len(names)==1
  (E/filename).write_bytes(z.read(names[0]))
from fat_image import FATImage
floppy=FATImage((V/'boot.img').read_bytes())
floppy.write('AUTOEXEC.BAT',b'@echo off\r\npath=a:\\;d:\\win98\r\nset temp=c:\\\r\nset tmp=c:\\\r\nmscdex.exe /d:oemcd001 /l:d\r\nd:\r\ncd \\win98\r\necho WINDOWS 98 SE 386 AUTOMATIC CPU DETECTION\r\nsetup.exe /nm /is\r\n')
(V/'boot.img').write_bytes(floppy.d)
out=R/'reports/se-automatic-v1';out.mkdir(parents=True,exist_ok=True)
recovery=(H/'winme-386-audit/prepare_recovery_mbr.py').read_text().replace("root=Path(__file__).resolve().parent;vm=root/'vm/install-386-v1';out=root/'reports/install-386-v1'","root=R;vm=V;out=OUT")
exec(compile(recovery,'SE recovery MBR with original two isolated tests','exec'),{'__file__':str(H/'winme-386-audit/prepare_recovery_mbr.py'),'R':R,'V':V,'OUT':out})
with (V/'disk.img').open('r+b') as f:f.write((out/'recovery-mbr-patched.bin').read_bytes());f.seek(0);assert f.read(512)==(out/'recovery-mbr-patched.bin').read_bytes()
ident=str(uuid.uuid4());cfg=(V/'86box.cfg').read_text().replace('[General]\n',f'[General]\nuuid = {ident}\nkbd_req_capture = 1\n').replace('cpu_family = am386dx','cpu_family = i386dx').replace('cpu_speed = 40000000','cpu_speed = 33333333').replace('Windows 98 Second Edition.iso','Windows 98 SE - 386 automatic CPU detection.iso')
(V/'86box.cfg').write_text(cfg)
(E/'86box_global.cfg').write_text(f'[Emulator]\nvmm_disabled = 0\nvmm_path = {(R/"vm70").as_posix()}\n')
(E/'vmm.ini').write_text(f'[General]\nlast_selection={V.name}\n\n[{ident}]\nsystem_name={V.name}\nconfig_file={(V/"86box.cfg").as_posix()}\nconfig_dir={V.as_posix()}\n')
report={'emulator':'86Box 7.0 alpha build 10294','archive_sha256_verified':True,'vm':str(V),'cpu':'Intel 80386 DX 33 MHz','fpu':'387','RAM_MiB':32,'HDD_MiB':504,'dynaRec':False,'ISO':str(H/'Windows 98 SE - 386 automatic CPU detection.iso'),'fresh_disk':True,'setup_command':'D:\\WIN98\\SETUP.EXE /NM /IS','custom_MBR':'Boot HDD when IO.SYS exists, otherwise floppy','boot_selection_tests':2,'other_guests_preserved':True,'started':False}
(out/'preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
