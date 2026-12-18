from lab import *
import sys
src=(BASE/'source/priority_timing.py').read_text(encoding='utf-8')
src=src.replace("O=P/'r10-performance-integration'",'O=Path('+repr(str(O))+')').replace("O/'priority-catalogue.json'","O/'timing-input.json'")
if len(sys.argv)>2 and sys.argv[2]=='hybrid':src=src.replace("O/'timing-input.json'","O/'hybrid-input.json'").replace("O/'USE16-timing'","O/'hybrid-timing'")
sys.path.insert(0,str(BASE/'source'))
exec(compile(src,'R10b-protected-USE16-timing','exec'),dict(__name__='__main__',__file__=__file__))
