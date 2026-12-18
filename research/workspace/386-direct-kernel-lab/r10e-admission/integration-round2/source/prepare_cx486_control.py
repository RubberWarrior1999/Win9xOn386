"""Reuse exactly the stopped private pair; change only helper identity and control CPU."""
from pathlib import Path
E=Path(__file__).resolve().parents[2];R=E/'integration-round2'
s=(R/'source/prepare_recovery_application.py').read_text()
s=s.replace("('me-apps-5','me-apps-6'),('fe-appdata-2','fe-appdata-3')","('me-apps-6','me-apps-7'),('fe-appdata-3','fe-appdata-4')")
s=s.replace("read('windows/me-apps-5/preparation.json')","read('windows/me-apps-6/preparation.json')")
s=s.replace("read('integration-round2/guest-apps-r3/build.json')['exe_sha256']","read('windows/me-apps-6/preparation.json')['benchmark_sha256']")
s=s.replace('windows/fe-appdata-3/disk.img','windows/fe-appdata-4/disk.img')
s=s.replace("cfg=cfg", "cfg=cfg") # Deliberately no Windows-driver selection changes.
needle="assert n==1;(new/'86box.cfg').write_text(cfg)"
assert needle in s
s=s.replace(needle,"assert n==1;assert 'cpu_family = am386dx' in cfg;cfg=cfg.replace('cpu_family = am386dx','cpu_family = cx486dlc');(new/'86box.cfg').write_text(cfg);prep.update(control_CPU='Cx486DLC40',control_changes_only_CPU_family=True,same_RAM_board_graphics_sound_and_disks=True)")
s=s.replace('integration-round2/recovery-application-preparation.json','integration-round2/cx486-control-preparation.json')
s=s.replace('Native recovery of stopped PnP installation; fixed observer and startup watch initialization, original game','Cx486DLC40 control of native PnP installation and original game; same board RAM Cirrus sound and disks; not Am386 validation')
exec(compile(s,'verified-image-reuse-for-Cx486-control','exec'),{'__name__':'cx486_preparation','__file__':str(__file__)})
