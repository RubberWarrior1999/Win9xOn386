"""Signed native UI/API reports. Success is per-contract, never errors==0 alone."""
from pathlib import Path
import sys,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
from checkpoint_view import fat_view
tag=sys.argv[1];assert tag.startswith('me-explorer-');case=E/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');result=read(f'windows/{tag}/results.json');uid=bytes.fromhex(prep['run_id']);r2=prep.get('diagnostic_variant','').startswith('ui-')
f=fat_class()(case/'disk.img')if(case/'disk.img').exists()else fat_view(case)
reports=[];retained={};files=['R10U21.BIN','R10U22.BIN']if r2 else['R10UX1.BIN','R10UX2.BIN'];pers='R10EP2.DAT'if r2 else'R10EPER.DAT'
try:
 for boot,name in enumerate(files,1):
  raw=f.read(name);assert raw and len(raw)==65536 and raw[16:32]==uid
  magic,n,errors,passno=struct.unpack_from('<4I',raw);assert magic==0x10e0da7a and passno==boot and n<2040
  rows=[list(struct.unpack_from('<8I',raw,256+32*j))for j in range(n)];bykind=collections.defaultdict(list)
  for row in rows:bykind[row[0]].append(row[1:])
  def one(k):return bykind[k][0]if bykind[k]else None
  def hr(x):return '0x'+format(x,'08X')
  desktop=one(10);caps=one(11);menu=one(12);np=one(20);mine=one(21);folder=one(22);cursor=one(23);store=one(1);rename=one(2)
  blits=bykind[51];palette=one(37);primary=one(39);contrasts=one(40)
  summary={'boot':boot,'UID':uid.hex(),'report_sha256':hashlib.sha256(raw).hexdigest(),'native_errors':errors,'rows':rows,'desktop_and_icons':bool(desktop and all(desktop[:5])),'display_caps':caps,'8bpp':bool(caps and caps[0]*caps[1]==8 and caps[2:4]==[640,480]),'Start_menu_native_window_visible':bool(menu and menu[1]and menu[3]),'foreground_class':raw[64:128].split(b'\0')[0].decode('ascii','replace'),'Notepad_text_loaded':bool(np and np[0]>31 and np[1]and np[2]and np[3]),'Minesweeper_window':bool(mine and mine[0]>31 and mine[1]),'Explorer_folder_window':bool(folder and folder[0]>31 and folder[1]),'Explorer_folder_items':folder[3]if r2 and folder else None,'cursor_moves':cursor[0]if cursor else 0,'storage_ok':bool(store and store[0]==boot and store[1]and store[2]==16384 and store[3]==0),'rename_delete_ok':bool(rename and all(rename[:3])),'DirectDrawCreate':[{ 'selection':r[0],'HRESULT':hr(r[1]),'object_nonnull':bool(r[2])}for r in bykind[33]],'IDirectDraw4_QueryInterface':[{ 'selection':r[0],'HRESULT':hr(r[1]),'interface_nonnull':bool(r[2])}for r in bykind[34]],'successful_memory_blits':sum(r[4]==0 and r[5]==0 and r[6]>0 for r in blits),'verified_memory_pixels':sum(r[6]for r in blits if r[4]==0 and r[5]==0),'memory_mismatch_bytes':sum(r[5]for r in blits),'palette_result':{'HRESULT':hr(palette[0]),'mismatch_entries':palette[1],'entries':palette[2]}if palette else None,'primary_Blt':{'HRESULT':hr(primary[0]),'before':hex(primary[1]),'after':hex(primary[2]),'pixels_requested':primary[3],'not_a_scanout_timing_measurement':True}if primary else None,'contrasting_primary_fills':contrasts,'actual_primary_change_demonstrated':bool(contrasts and contrasts[0]==0 and contrasts[2]==0 and contrasts[1]!=contrasts[3]),'DirectSoundCreate':{'HRESULT':hr(one(60)[2]),'object_nonnull':bool(one(60)[3])}if one(60)else None,'DirectInputCreateA':{'HRESULT':hr(one(62)[2]),'object_nonnull':bool(one(62)[3])}if one(62)else None,'keyboard_capabilities':one(64)}
  reports.append(summary);retained[name]=raw
 data=f.read(pers);expected=bytes((i*37+(i>>8))&255 for i in range(16384));expected=uid+expected[16:];assert data==expected;retained[pers]=data
 checks={}
 old=read('integration-round1/installed-DirectX-components.json')['me']['components']
 for name in ['DDRAW.DLL','DSOUND.DLL','DINPUT.DLL']:
  raw=f.read('WINDOWS/SYSTEM/'+name);expected=next(r['sha256']for r in old if r['guest_path'].endswith('/'+name));checks[name]={'system_provider_sha256':hashlib.sha256(raw).hexdigest(),'matches_Me8':hashlib.sha256(raw).hexdigest()==expected,'root_override_present':bool(f.read(name)),'Windows_directory_override_present':bool(f.read('WINDOWS/'+name))}
finally:f.close()
index={}
with(case/'native-reports.zlibpack').open('wb')as pack:
 for name,raw in retained.items():
  comp=zlib.compress(raw,9);assert zlib.decompress(comp)==raw;index[name]={'offset':pack.tell(),'compressed_bytes':len(comp),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()};pack.write(comp)
write(f'windows/{tag}/native-reports-index.json',{'pack_sha256':sha(case/'native-reports.zlibpack'),'files':index,'compression_verified':True})
summary={'UTC':now(),'UID':uid.hex(),'case':tag,'diagnostic_variant':prep.get('diagnostic_variant','dx-r1'),'reports':reports,'persistence_full16384byte_pattern_after_native_reboot':True,'provider_files':checks,'native_reboot_observed':result['second_native_boot_observed']and result['no_host_reset_commands'],'native_shutdown_verified':result['native_shutdown_verified'],'unplanned_WinR_input_in_R1':not r2 and (case/'control-response-0d6917a99e263aa6.json').exists(),'native_menu_evidence_pass':all(r['Start_menu_native_window_visible']for r in reports),'folder_items_checked':r2,'finite_sample_not_prolonged_stability':True,'Windows_binary_optimizations_installed':0}
summary['UI_and_presentation_contract_pass']=r2 and all(r['native_errors']==0 and r['desktop_and_icons']and r['8bpp']and r['Start_menu_native_window_visible']and r['Notepad_text_loaded']and r['Minesweeper_window']and (r['Explorer_folder_items']or 0)>=3 and r['cursor_moves']==24 and r['storage_ok']and r['rename_delete_ok']and r['actual_primary_change_demonstrated']for r in reports)and summary['native_reboot_observed']and summary['native_shutdown_verified']
write(f'windows/{tag}/native-analysis.json',summary)
print(json.dumps({k:v for k,v in summary.items()if k!='reports'},indent=2),flush=True)
for r in reports:print('BOOT',r['boot'],json.dumps({k:v for k,v in r.items()if k not in['rows','UID','report_sha256']}),flush=True)
