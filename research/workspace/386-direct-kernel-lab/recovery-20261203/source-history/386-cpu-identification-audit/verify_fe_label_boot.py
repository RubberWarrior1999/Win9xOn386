from pathlib import Path
import json
root=Path(__file__).resolve().parent
records=json.loads((root/'98fe/cpu-registry-after-boot.json').read_text())
key=next(r for r in records if r['key'].endswith('CentralProcessor\\0'))
value=next(v for v in key['values'] if v['name']=='Identifier')
assert value=={'name':'Identifier','kind':1,'value':'80386'}
report={'registry_value_verified_after_reboot':True,'value':value,'Windows_98_desktop_visually_observed':True,'System_Properties_label_visually_verified':False,'reason':'Synthetic keyboard/mouse input is not reaching the emulated guest','guest_PID':25004,'cpu_configuration':'Intel i386DX 33 MHz / 387 / 32 MB','registry_evidence':'cpu-registry-after-boot.json','backup':'disk-before-manual-80386.img','label_is_manual':True}
(root/'98fe/registry-label-boot-verification.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
