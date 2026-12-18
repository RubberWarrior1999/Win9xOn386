"""Add tested floppy boot dispatch to the stopped, isolated test disk."""
from pathlib import Path
O=Path(__file__).resolve().parent;H=O.parents[1];V=O/'legacy-cab-vm';OUT=O/'microsoft-validation'
source=(H/'winme-386-audit/prepare_recovery_mbr.py').read_text().replace("root=Path(__file__).resolve().parent;vm=root/'vm/install-386-v1';out=root/'reports/install-386-v1'","root=H;vm=V;out=OUT")
exec(compile(source,'Isolated extraction VM boot dispatch','exec'),{'__file__':str(H/'winme-386-audit/prepare_recovery_mbr.py'),'H':H,'V':V,'OUT':OUT})
with (V/'disk.img').open('r+b') as f:f.write((OUT/'recovery-mbr-patched.bin').read_bytes())
print('Boot dispatch fixed in stopped diagnostic disk only.')
