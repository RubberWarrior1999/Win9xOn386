"""Verify native registry return codes and persisted ISA configuration."""
from common import *
import sys,types,struct
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag='me-graphics-6-config';case=O/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');expected=read(f'windows/{tag}/ISA-resource-source.json')
assert (case/'results.json').exists(),'VM must be closed'
f=fat_class()(case/'disk.img')
try:log=f.read('R10ERES.BIN');hive=f.read('WINDOWS/SYSTEM.DAT')
finally:f.close()
assert log and len(log)==4096 and log[0x3c0:0x3d0].hex()==prep['run_id'],'No signed current-run native report'
fields=dict(zip(['open_device','device_key','query_BootConfig','set_BootConfig','query_bytes','query_type','flush_device','unused','open_profile','profile_key','set_fonts','set_fixedfon','set_oemfonts','flush_profile'],struct.unpack_from('<14I',log,0xc00)))
path=P/'recovery-20261203/source-history/winme-386-audit/read_creg70.py';m=types.ModuleType('creg_resource_check');exec(compile(path.read_text(),str(path),'exec'),m.__dict__)
class BytesPath:
 def read_bytes(self):return hive
rows=m.parse(BytesPath());values={k.lower():{n:(t,b) for n,t,b in v} for k,v in rows};device=values['\\enum\\root\\*pnp0900\\0000'];profile=values['\\config\\0001\\display\\settings'];boot=device.get('BootConfig');fonts={n:profile.get(n) for n in ['fonts.fon','fixedfon.fon','oemfonts.fon']}
persisted=boot is not None and boot[0]==3 and boot[1].hex()==expected['hex']
native=fields['open_device']==0 and fields['query_BootConfig']==2 and fields['set_BootConfig']==0 and fields['flush_device']==0 and fields['open_profile']==0 and all(fields[n]==0 for n in ['set_fonts','set_fixedfon','set_oemfonts','flush_profile'])
result={'UTC':now(),'UID':prep['run_id'],'native_fields':fields,'native_operations_succeeded':native,'persisted_BootConfig_matches_source':persisted,'persisted_BootConfig_bytes':len(boot[1]) if boot else None,'source_serialization_version_retained':expected['serialized_version'],'font_values':{n:{'type':v[0],'value':v[1].rstrip(b'\0').decode('cp1252')} if v else None for n,v in fonts.items()},'SYSTEM_DAT_sha256':hashlib.sha256(hive).hexdigest(),'resource_configuration_applied':native and persisted,'CM_acceptance_and_Cirrus8bpp_still_require_next_boot':True,'no_device_problem_status_value_changed_by_program':True}
(case/'native-resource-report.bin').write_bytes(log);write('Me-native-resource-restore.json',result);print(json.dumps(result,indent=2),flush=True)
