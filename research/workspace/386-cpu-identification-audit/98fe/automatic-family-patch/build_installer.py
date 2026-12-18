"""Adapt the verified offline FAT16 writer for this FE change."""
from pathlib import Path
OUT=Path(__file__).resolve().parent;AUDIT=OUT.parents[1]
source=(AUDIT/'me/post-ac-diagnostics/install_sysdm_and_probe.py').read_text()
source=source.replace('winme-386-audit/vm70/Me - 386 - boot diagnosis/disk.img','win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img')
source=source.replace('disk-before-sysdm-and-msinfo-probe.img','disk-before-automatic-family.img')
source=source.replace('installed/WINDOWS/SYSTEM/SYSDM.CPL','SYSDM-before.CPL').replace('SYSDM-legacy-family.CPL','SYSDM-automatic-family.CPL')
source=source.replace('MEDIAG','FECPUPRF').replace("'FECPUPRF-tests.json'","'proof-tests.json'")
source=source.replace('installed/WINDOWS/WIN.INI','WIN-before.INI')
needle="cp,ce=find('SYSDM.CPL',sp);actual,_=get(ce);assert actual==old"
assert needle in source
source=source.replace(needle,needle+"\n rp,re=find('SYSTEM.DAT',wp);regold,regslack=get(re);assert regold==(OUT/'SYSTEM-before.DAT').read_bytes();regnew=(OUT/'SYSTEM-without-manual-label.DAT').read_bytes();assert len(regnew)==len(regold)")
source=source.replace("b'FECPUPRF  EXE'","b'FECPUPRFEXE'")
source=source.replace('rewrite(ce,new);rewrite(ie,newini)','rewrite(ce,new);rewrite(re,regnew);rewrite(ie,newini)')
source=source.replace('assert get(ce)[0]==new','assert get(ce)[0]==new\n assert get(re)[0]==regnew')
source=source.replace('ranges=positions(ce)+positions(ie)','ranges=positions(ce)+positions(re)+positions(ie)')
source=source.replace("'SYSDM_changed_bytes':2","'SYSDM_changed_bytes':4")
source=source.replace("'CPU_registry_not_written_by_installer':True","'manual_CPU_Identifier_removed':True,'fixed_CPU_label_not_added_by_installer':True")
source=source.replace('VMM_CPU_detection_patch_unchanged','existing_FE_CPU_detection_unchanged')
(OUT/'install.py').write_text(source)
print('Prepared FE installer; backup, same-size CPL/registry edits, one-shot helper, exact disk-diff verification')
