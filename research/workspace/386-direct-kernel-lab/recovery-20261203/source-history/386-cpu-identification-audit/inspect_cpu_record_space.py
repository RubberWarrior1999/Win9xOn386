from pathlib import Path
import struct,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'winme-386-audit'))
from read_creg70 import parse
p=root/'98fe/registry-snapshot-before-label/WINDOWS/SYSTEM.DAT'
b=p.read_bytes();u=lambda p:struct.unpack_from('<I',b,p)[0];h=lambda p:struct.unpack_from('<H',b,p)[0]
record=next(r for r in parse(p,True) if r[0].endswith('CentralProcessor\\0'))
at=u(8);target=record[2]
for idx in range(h(16)):
    end=at+u(at+4)
    if at<=target<end:
        print('BLOCK',at,end,'HEADER',b[at:at+32].hex(),'unused',u(at+8),'used',hex(u(at+16)))
        p=at+32;entries=[]
        while p+20<=end and u(p) and p+u(p)<=end:
            entries.append((p,u(p),h(p+4),u(p+8)));p+=u(p)
        j=next(i for i,e in enumerate(entries) if e[0]==target)
        print('NEXT RECORDS',entries[j:j+5]);print('TAIL',p,end-p,'FREE',[e for e in entries if e[2]==65535][:15])
    at=end
