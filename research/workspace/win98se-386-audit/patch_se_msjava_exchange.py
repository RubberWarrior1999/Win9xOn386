"""Port the exchange-loop fix to the independently checked SE MSJAVA binary."""
from pathlib import Path
import hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
old=(O/'MSJAVA.DLL').read_bytes()
assert hashlib.sha256(old).hexdigest()=='cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045'
p=(R.parent/'winme-386-audit/patch_msjava_exchange70.py').read_text()
p=p.replace("r=root/'reports/install-386-v2/boot-failure'","r=root/'reports/se-msxml-load-error'")
p=p.replace("r/'java-stage70/installed/WINDOWS/SYSTEM/MSJAVA.DLL'","r/'MSJAVA.DLL'")
p=p.replace('rva=0x1860','rva=0x1448')
exec(compile(p,'Windows 98 SE MSJAVA exchange patch','exec'),{'__file__':str(R/'patch_se_msjava_exchange.py')})
