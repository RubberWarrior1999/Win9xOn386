from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'extract_live_drivers70.py').read_text().replace('hardware-protection-live','rundll32-kernel32-live')
s=s.replace("exec(compile(s,str(__file__),'exec'))", "s=s.replace(\"'SETUPLOG.TXT'\",\"'SETUPLOG.TXT','FAULTLOG.TXT','RUNDLL32.EXE','NETLOG.TXT','DETLOG.TXT','WININIT.INI','WININIT.LOG'\")\nexec(compile(s,str(__file__),'exec'))")
exec(compile(s,str(__file__),'exec'))
