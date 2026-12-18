"""Preserve both closed states, fix private CMOS, add local PnP audio and signed data."""
from pathlib import Path
import sys,types,ctypes,shutil,os,re
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
require('prepare-local-audio-and-real-application',100_000_000)
assert read('windows/me-apps-4/results.json')['native_shutdown_verified']and read('windows/fe-appdata-1/results.json')['native_shutdown_verified']
meta=read('integration-round2/guest-apps-r3/build.json');uid=bytes.fromhex(meta['UID']);exe=R/'guest-apps-r3/R10EUX.EXE';assert sha(exe)==meta['exe_sha256']
# Closed FE state matches FE-DX1. Use a SMALL INDEPENDENT pack copy: no hardlink.
old=E/'windows/fe-appdata-1';new=E/'windows/fe-appdata-2';assert not new.exists();cp=read('windows/fe-r10e-dx1/disk-checkpoint.json');assert sha(old/'disk.img')==cp['target_sha256']
assert not(old/'disk-checkpoint.json').exists();srcpack=E/'windows/fe-r10e-dx1/disk-checkpoint.zlibdelta';newpack=old/'disk-checkpoint.zlibdelta';assert not newpack.exists()and srcpack.stat().st_size<1_000_000
with newpack.open('xb')as target:target.write(srcpack.read_bytes())
assert sha(newpack)==cp['pack_sha256']and not os.path.samefile(srcpack,newpack)and newpack.stat().st_nlink==1
cp.update(private_case='fe-appdata-1',raw_released=False,independent_small_checkpoint_copy_from='windows/fe-r10e-dx1',no_shared_checkpoint_inode=True);cp.pop('raw_reused_for',None);write('windows/fe-appdata-1/disk-checkpoint.json',cp)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];handle=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert handle!=ctypes.c_void_p(-1).value;k.CloseHandle(handle)
new.mkdir();shutil.copytree(old/'nvr',new/'nvr');shutil.copy2(old/'86box.cfg',new/'86box.cfg');(old/'disk.img').rename(new/'disk.img');cp.update(raw_released=True,raw_reused_for=str(new/'disk.img'));write('windows/fe-appdata-1/disk-checkpoint.json',cp);dp=read('windows/fe-appdata-1/preparation.json');dp.update(prior_checkpoint=str(old/'disk-checkpoint.json'),role='Existing private FE data disk, signed for Me5, no FE boot');write('windows/fe-appdata-2/preparation.json',dp)
f=fat_class()(new/'disk.img',True)
try:assert f.find('R10EDATA.ID')is None;f.write('R10EDATA.ID',uid);assert f.read('R10EDATA.ID')==uid
finally:f.close()
args=sys.argv[:];sys.argv=['reuse_private','me-apps-4','me-apps-5','guest-expanded-pixels']
try:exec(compile((E/'source/reuse_private.py').read_text(),'same-verified-closed-image-reuse','exec'),{'__name__':'private_audio_reuse'})
finally:sys.argv=args
case=E/'windows/me-apps-5';f=fat_class()(case/'disk.img',True)
try:assert f.find('R10A51.BIN')is None;f.write('R10EUX.EXE',exe.read_bytes());assert hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()==meta['exe_sha256']
finally:f.close()
nv=case/'nvr/asus386.nvr';before=nv.read_bytes();assert before[0x12]==0xf0 and before[0x19]==47 and before[0x1a]==0 and before[0x1b:0x24]==before[0x24:0x2d];(case/'CMOS-before-data-drive.bin').write_bytes(before);after=bytearray(before);after[0x12]=0xff;after[0x1a]=47;after[0x2e:0x30]=(sum(after[0x10:0x2e])&65535).to_bytes(2,'big');nv.write_bytes(after)
iso=P.parent/'Windows Me - 386 ISA R6e experimental.iso';rom=P.parent/'winme-386-audit/emulator70/roms/sound/creative/CT2941 PnP.BIN';assert iso.is_file()and rom.is_file()
cfg=(case/'86box.cfg').read_text();cfg,n=re.subn(r'^hdd_02_fn\s*=.*$',lambda m:'hdd_02_fn = '+str(new/'disk.img'),cfg,flags=re.M);assert n==1 and '[Sound]'not in cfg and 'cdrom_01_image_path'not in cfg
cfg=cfg.replace('cdrom_01_speed = 24','cdrom_01_speed = 24\ncdrom_01_image_path = '+str(iso));cfg+='\n[Sound]\nsndcard = sb16_pnp\n';(case/'86box.cfg').write_text(cfg)
prep=read('windows/me-apps-5/preparation.json');prep.update(run_id=uid.hex(),benchmark_sha256=meta['exe_sha256'],guest_variant='integration-round2/guest-apps-r3',purpose='Signed data-volume discovery, native PnP audio/PCM probe, original game; prior Explorer delayed painting not repeated',secondary_existing_private_image=str(new/'disk.img'),CMOS_change={'12':'F0→FF','1A':'00→2F','geometry_already_identical_to_current_C':True,'checksum_recomputed':True},local_PnP_audio={'device':'sb16_pnp','PnP_ROM':str(rom),'PnP_ROM_sha256':sha(rom),'driver_runtime_available':False},installation_ISO_readonly_driver_source=str(iso),initial_HDD_sha256=sha(case/'disk.img'),game_data_marker_uid=uid.hex(),Windows_binary_optimizations_applied=False)
write('windows/me-apps-5/preparation.json',prep);write('integration-round2/audio-application-preparation.json',{'UTC':now(),'UID':uid.hex(),'Me_case':'me-apps-5','data_case':'fe-appdata-2','no_new_raw_images':True,'previous_states_checkpointed':True,'CMOS_changed_offsets':[i for i,(a,b)in enumerate(zip(before,after))if a!=b],'ISO_written':False,'sound_device_driver_not_yet_validated':True})
sample('audio-application-prepared',True);print('Prepared',uid.hex(),'private CMOS D enabled, signed data volume and local PnP sound. No runtime success claimed.',flush=True)
