"""Reuse the read-only exception watcher against the selected SE instance."""
from pathlib import Path
R=Path(__file__).resolve().parent;H=R.parent
source=(H/'winme-386-audit/watch_guest_exceptions70.py').read_text().replace("out=root/'reports/install-386-v2/boot-failure'/(sys.argv[3]if len(sys.argv)>3 else 'normal-explorer-watch70');out.mkdir(exist_ok=True)","out=root/'reports/se-msxml-load-error/exceptions'/('pid-'+sys.argv[1])/__import__('datetime').datetime.now(__import__('datetime').timezone.utc).strftime('%Y%m%d-%H%M%S');out.mkdir(parents=True,exist_ok=True)")
exec(compile(source,'SE read-only exception watch','exec'),{'__file__':str(R/'watch_se_exceptions.py')})
