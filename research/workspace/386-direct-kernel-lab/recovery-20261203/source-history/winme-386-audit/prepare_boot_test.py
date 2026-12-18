from pathlib import Path
import struct,shutil
root=Path(__file__).resolve().parent;vm=root/'vm/boot-386';vm.mkdir(parents=True,exist_ok=True)
shutil.copy2(root/'Windows Me - DOS boot floppy.img',vm/'boot.img')
nvr=vm/'nvr';nvr.mkdir(exist_ok=True)
c=bytearray((root.parent/'win98se-386-audit/vm/original/nvr/asus386.nvr').read_bytes())
c[0x10]=0x40;c[0x12]=0;c[0x19]=0;c[0x1a]=0;c[0x14]=(c[0x14]&0x3f)|1
c[0x2e:0x30]=(sum(c[0x10:0x2e])&65535).to_bytes(2,'big')
(nvr/'asus386.nvr').write_bytes(c)
cfg=f'''[General]
confirm_exit = 0
sound_gain = -100
vid_renderer = qt_software

[Machine]
machine = asus386
cpu_family = am386dx
cpu_speed = 40000000
cpu_multi = 1
cpu_use_dynarec = 0
fpu_type = 387
mem_size = 32768
time_sync = disabled

[Video]
gfxcard = vga

[Input devices]
keyboard_type = keyboard_ps2
mouse_type = msserial

[Storage controllers]
fdc = internal
hdc_1 = ide_isa_2ch

[Floppy and CD-ROM drives]
fdd_01_type = 35_2hd
fdd_01_fn = {(vm/'boot.img').as_posix()}
fdd_02_type = none
cdrom_01_ide_channel = 1:0
cdrom_01_image_path = {(root.parent/'Windows Me (101 - Retail Full).iso').as_posix()}
cdrom_01_parameters = 0, atapi
cdrom_01_speed = 24
'''
(vm/'86box.cfg').write_text(cfg)
print(vm)
