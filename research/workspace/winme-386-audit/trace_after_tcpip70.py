from pathlib import Path
import sys
root=Path(__file__).resolve().parent
s=(root/'trace_boot70.py').read_text()
s=s.replace("s=s.replace('started < 120','started < 600')", "s=s.replace('started < 120','started < 300')\ns=s.replace(\"pid = int((vm / 'pid.txt').read_text().strip())\",\"pid = \"+sys.argv[1])\ns=s.replace(\"reports/install-386-v2/boot-failure/86box70\",\"reports/install-386-v2/boot-failure/after-tcpip70\")\ns=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')")
if len(sys.argv)>2:s=s.replace('after-tcpip70',sys.argv[2])
exec(compile(s,str(__file__),'exec'))
