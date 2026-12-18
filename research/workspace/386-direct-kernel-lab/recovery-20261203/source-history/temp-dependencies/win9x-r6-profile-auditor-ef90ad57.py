from pathlib import Path
import cProfile,pstats
T=Path(r'C:\Users\user\AppData\Local\Temp');code=(T/'win9x-r6-fast-arithmetic.py').read_text()
code=code.replace("s=s.replace(\"O=P/'r6/arithmetic'\",\"O=P/'r6/arithmetic-v2'\")","s=s.replace(\"O=P/'r6/arithmetic'\",\"O=P/'r6/arithmetic-profile'\")")
code=code.replace("exec(compile(s,'fast-conservative-arithmetic','exec'),globals())","s=s.replace('reports=[];started=',\"groups={h:rr for h,rr in groups.items()if rr[0]['name'].lower()=='opengl32.dll'and rr[0]['system']=='98fe'}\\nreports=[];started=\")\nexec(compile(s,'fast-conservative-arithmetic','exec'),globals())")
prof=cProfile.Profile();prof.enable();exec(compile(code,'profile-auditor','exec'),globals());prof.disable();prof.dump_stats(str(T/'win9x-auditor.prof'));pstats.Stats(prof).sort_stats('cumtime').print_stats(15)
