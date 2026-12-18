"""Prepare exact caller benchmark against preserved R4; no VM/images created."""
from pathlib import Path
import sys,json,hashlib,struct
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python')]
import pefile
r4=json.loads((P/'r4/build.json').read_text());ref=next(r for r in r4 if r['system']=='me' and r['file']=='nic1394.sys')
path=Path(ref['output']);raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==ref['output_sha256']
pe=pefile.PE(data=raw);driverbase=0x100000;stubbase=0x180000;dest=0x11000
image=bytearray(pe.get_memory_mapped_image());delta=driverbase-pe.OPTIONAL_HEADER.ImageBase;fixups=[]
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for e in block.entries:
  if not e.type:continue
  assert e.type==3 and e.rva+4<=len(image)
  prior=struct.unpack_from('<I',image,e.rva)[0];struct.pack_into('<I',image,e.rva,(prior+delta)&0xffffffff);fixups.append(e.rva)
struct.pack_into('<I',image,0xaba8,stubbase)
post=pe.get_data(0x4367,12);assert post.hex()=='8b56108b4e0c8b7e208d460c'
old=b'\x51\x57\xe8'+struct.pack('<i',driverbase+0x6574-(dest+7))+post
new=bytes.fromhex('f0094c27003bc9')+post;assert len(old)==len(new)==19
pairs=[('AA_R4_caller',old.hex(),old.hex(),0),('NIC4360_native_LOCK_OR',old.hex(),new.hex(),0)]
s=(N/'source/generated_flags_pit.py').read_text();start=s.index('PAIRS=');end=s.index('\nTIMER=',start);s=s[:start]+f'PAIRS={pairs!r}'+s[end:]
s=s.replace('timing-FLAGS-r1','timing-NIC4360-R4-r1')
start=s.index('INPUTS=');end=s.index('\n\ndef farcall',start)
inputs=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x8001c','mov ecx,0x10000','mov edx,0x2468abcd',
 'mov ebx,0x1234ffff','mov ebp,0x1337fffe','mov dword ptr [0x8001c],0','push 0x8d7','popfd']
s=s[:start]+f'INPUTS={inputs!r}'+s[end:]
needle=' assert BASE+at<TIMER';assert s.count(needle)==1
insertion=f''' aux_image=bytes.fromhex({bytes(image).hex()!r});aux_source=BASE+at;image[at:at+len(aux_image)]=aux_image;at=(at+len(aux_image)+15)&~15
 aux_stub=bytes.fromhex('8b442404f00fb111c20400');stub_source=BASE+at;image[at:at+len(aux_stub)]=aux_stub;at=(at+len(aux_stub)+15)&~15
'''
s=s.replace(needle,insertion+needle)
needle=" # Native untimed full-state controls are independent of the measurement loop.";assert s.count(needle)==1
s=s.replace(needle," code+=copy(aux_source,0x100000,len(aux_image))+copy(stub_source,0x180000,len(aux_stub))+['mov dword ptr [0x8000c],0x12345678','mov dword ptr [0x80010],0x87654321','mov dword ptr [0x80020],0x89abcdef']\n"+needle)
# The high copied driver is outside the disk-loader payload, timers and stack.
needle=" regions=[('body'";assert s.count(needle)==1
s=s.replace(needle," regions=[('loaded_R4_driver',0x100000,0x100000+len(aux_image)),('reference_CAS_stub',0x180000,0x180000+len(aux_stub)),('object',0x80000,0x80130),('body'")
start=s.index("    contracts={t['name']:");end=s.index('    rows=',start)
controls='''    for k,(name,old,new,alignment) in enumerate(PAIRS):
     snaps=[struct.unpack('<9I',read(MAIL+0x3000+(k*2+v)*64,36)) for v in [0,1]]
     expected=(0x89abcdef,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x87654321,0x12345678,0x8000c)
     assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
     assert snaps[0][8]==snaps[1][8]==0x46,(name,snaps)
     assert struct.unpack('<I',read(0x8001c,4))[0]==0x10000
     snapshots.append({'case':name,'all_GPR_full_FLAGS_and_target_checked':True,'snapshots':snaps})
'''
s=s[:start]+controls+s[end:]
s=s.replace("'conditional_flag_contracts_not_Windows_admission':True", "'caller_projection_not_Windows_admission':True,'reference_is_preserved_R4_not_assumed_current_R6e':True,'full_R4_CPU_guard_and_helper_cost_included':True")
compile(s,'prepared-NIC-caller-PIT','exec')
target=N/'source/generated_nic4360_pit.py';assert not target.exists();target.write_text(s,encoding='utf-8')
manifest={'preserved_reference':str(path),'reference_SHA256':ref['output_sha256'],'reference_R4_guard_and_helper_included':True,
 'actual_R6e_payload_identity_still_pending':True,'generated_source':str(target),'generated_source_SHA256':hashlib.sha256(target.read_bytes()).hexdigest(),
 'driver_runtime_base':hex(driverbase),'driver_loaded_bytes':len(image),'HIGHLOW_count':len(fixups),
 'driver_image_SHA256_after_test_relocations':hashlib.sha256(image).hexdigest(),'pairs':pairs,'body_bytes_excluding_RET':19,
 'USE32':True,'profiles':['386','dx2','dx4','am5x86','am5x86_160'],'images_created':False,'VM_started':False,
 'native_byte_state_controls_and_PIT_measurements_pending':True,'one_private_floppy_estimate_bytes_per_profile':1474560,
 'current_priority':'complete existing FLAGS queue, qualify USE32 observer, native Windows baseline; do not start a second waiting VM coordinator'}
(N/'NIC4360-PIT-preparation.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps({'prepared':True,'loaded_R4_bytes':len(image),'HIGHLOW':len(fixups),'images_created':False,'VM_started':False}))
