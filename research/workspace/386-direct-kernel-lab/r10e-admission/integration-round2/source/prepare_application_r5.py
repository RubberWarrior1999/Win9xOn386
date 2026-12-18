"""Reuse the verified closed private pair, preserving both full reconstruction recipes."""
from pathlib import Path
import sys, ctypes, shutil, os, re, zlib
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from resources import require, sample
sys.path.insert(0, str(B/'source'))
from vm_support import fat_class
R = E/'integration-round2'
require('private-application-R4-preparation', 20_000_000)
build = read('integration-round2/guest-apps-r5/build.json')
program = R/'guest-apps-r5/R10EUX.EXE'
assert sha(program) == build['exe_sha256']
uid = bytes.fromhex(build['UID'])
assert program.read_bytes().count(uid) == 1
pairs = [('me-apps-8','me-apps-9'),('fe-appdata-5','fe-appdata-6')]
k = ctypes.windll.kernel32
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
k.CreateFileW.restype=ctypes.c_void_p
k.CloseHandle.argtypes=[ctypes.c_void_p]
for oldtag, newtag in pairs:
    old=(E/'windows'/oldtag).resolve(); new=(E/'windows'/newtag).resolve()
    assert old.is_relative_to((E/'windows').resolve()) and new.is_relative_to((E/'windows').resolve())
    assert not new.exists()
    cp=read(f'windows/{oldtag}/disk-checkpoint.json')
    assert not cp['native_guest_shutdown'] and cp['reconstruction_byte_for_byte_verified']
    assert sha(old/'disk.img')==cp['target_sha256']
    assert sha(old/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
    assert (old/'disk.img').stat().st_nlink==1
    handle=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None)
    assert handle!=ctypes.c_void_p(-1).value
    k.CloseHandle(handle)
changes=[]
for oldtag,newtag in pairs:
    old=E/'windows'/oldtag;new=E/'windows'/newtag
    new.mkdir();shutil.copytree(old/'nvr',new/'nvr');shutil.copy2(old/'86box.cfg',new/'86box.cfg')
    (old/'disk.img').rename(new/'disk.img')
    cp=read(f'windows/{oldtag}/disk-checkpoint.json')
    cp.update(raw_released=True,raw_reused_for=str(new/'disk.img'))
    write(f'windows/{oldtag}/disk-checkpoint.json',cp)
    prep=read(f'windows/{oldtag}/preparation.json')
    f=fat_class()(new/'disk.img',True)
    name='R10EUX.EXE'if newtag.startswith('me-')else'R10EDATA.ID'
    try:
        before=f.read(name);assert before is not None
        protected={}
        if newtag.startswith('me-'):
            assert hashlib.sha256(before).hexdigest()==prep['benchmark_sha256']
            for module in prep['modules']:
                path='WINDOWS/SYSTEM/'+module
                content=f.read(path);assert content is not None
                protected[path]=hashlib.sha256(content).hexdigest()
            journal=f.read('R10A51.BIN')
            if journal is not None:
                archive=R/'Me8-final-native-disk-journal.zlib'
                assert not archive.exists();archive.write_bytes(zlib.compress(journal,9))
                assert zlib.decompress(archive.read_bytes())==journal
                write('integration-round2/Me8-final-native-disk-journal.json',{'UTC':now(),'SHA256':hashlib.sha256(journal).hexdigest(),'bytes':len(journal),'UID':journal[16:32].hex(),'after_native_OS_shutdown':False,'not_automatically_a_completed_phase':True})
            payload=program.read_bytes()
        else:
            assert before==bytes.fromhex(prep['run_id'])
            payload=uid
        f.write(name,payload);f.f.flush();os.fsync(f.f.fileno())
        assert f.read(name)==payload
        for path,digest in protected.items():assert hashlib.sha256(f.read(path)).hexdigest()==digest
        changes.append({'case':newtag,'guest_file':name,'before_SHA256':hashlib.sha256(before).hexdigest(),'after_SHA256':hashlib.sha256(payload).hexdigest(),'new_bytes':len(payload),'protected_Windows_hashes_unchanged':protected})
    finally:f.close()
    prep.update(run_id=uid.hex(),reused_verified_checkpoint=str(old/'disk-checkpoint.json'),
                parent_was_not_natively_shutdown=True,native_filesystem_recovery_required=True,
                private_helper_freshly_compiled=True,initial_HDD_sha256=sha(new/'disk.img'),
                run_id_file_offset=payload.index(uid),run_id_image_offsets=None)
    if newtag.startswith('me-'):
        prep.update(benchmark_sha256=sha(program),benchmark_host_copy=str(program),
                    secondary_existing_private_image=str(E/'windows/fe-appdata-6/disk.img'),
                    game_data_marker_uid=uid.hex(),purpose='Original game and native device/caps/format query; diagnostic DirectSoundCreate not prerequisite',
                    actual_DirectSound_playback_not_yet_verified=True,observer_SHA256=read('integration-round2/IID-observer-contract.json')['exe_SHA256'])
        cfg=(new/'86box.cfg').read_text()
        assert 'cpu_family = cx486dlc' in cfg
        cfg,n=re.subn(r'^hdd_02_fn\s*=.*$',lambda _: 'hdd_02_fn = '+str(E/'windows/fe-appdata-6/disk.img'),cfg,flags=re.M)
        assert n==1
        (new/'86box.cfg').write_text(cfg)
    write(f'windows/{newtag}/preparation.json',prep)
write('integration-round2/application-r5-preparation.json',{'UTC':now(),'UID':uid.hex(),'changes':changes,'previous_OS_shutdown_verified':False,'previous_shutdown_unknown_at_resume':True,'new_full_RAW_images':0,'Windows_optimizations':0,'ISO_modified':False,'fresh_helper_not_identity_rebound':True,'same_Cx486DLC_RAM_Cirrus_SB16_and_private_disks':True})
sample('private-R4-prepared',True)
print('Prepared R4 private pair:',uid.hex())
