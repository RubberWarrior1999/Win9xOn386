"""Private metadata repair hypothesis. No arithmetic/native code byte is changed."""
from lab import *
from vm_support import fat_class
import shutil,re,struct
patches=json.loads((P/'r3/patches.json').read_text());variants={}
for system in ['98fe','98se','me']:
    path=Path(patches[system]['dibeng.dll']['path']);b=bytearray(path.read_bytes());h=struct.unpack_from('<I',b,60)[0];assert b[h:h+2]==b'NE';before=b[h+0x37:h+0x3c].hex();b[h+0x37]&=~8;b[h+0x38:h+0x3c]=bytes(4)
    target=O/'fastload-repair'/system/'dibeng.dll';target.parent.mkdir(parents=True,exist_ok=True);assert not target.exists();target.write_bytes(b)
    changes=[{'file_offset':hex(n),'old':f'{a:02x}','new':f'{c:02x}'} for n,(a,c) in enumerate(zip(path.read_bytes(),b)) if a!=c];assert all(h+0x37<=int(c['file_offset'],16)<h+0x3c for c in changes)
    variants[system]={'source':str(path),'source_sha256':sha(path),'output':str(target),'sha256':sha(target),'header_offset':hex(h),'before_NE37_to3B':before,'after_NE37_to3B':b[h+0x37:h+0x3c].hex(),'changed_bytes':changes,'code_and_relocation_tables_unchanged':True,'production_approved':False}
save('fastload-repair/patches.json',variants)
src=O/'windows-profiles/98fe-386-cirrus-setupapi'
stock=next((P/'full-audit/stock/98fe').rglob('dibeng.dll'))
for label,cpu,dib in [('stock-dlc','cx486dlc',stock),('fixed-am386','am386dx',Path(variants['98fe']['output'])),('fixed-dlc','cx486dlc',Path(variants['98fe']['output']))]:
    dest=O/'fastload-controls'/label;assert not dest.exists();dest.mkdir(parents=True)
    shutil.copy2(src/'disk.img',dest/'disk.img');f=fat_class()(dest/'disk.img',True);f.write('BENCH.EXE',(O/'guest-mode8/BENCH.EXE').read_bytes());f.write('WINDOWS/SYSTEM/DIBENG.DLL',dib.read_bytes());f.close()
    shutil.copytree(src/'nvr',dest/'nvr');cfg=(src/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+cpu,cfg);(dest/'86box.cfg').write_text(cfg,encoding='utf-8');prep=json.loads((src/'preparation.json').read_text());prep['benchmark_sha256']=sha(O/'guest-mode8/BENCH.EXE');prep['modules']['dibeng.dll'].update(profile_host_copy=str(dib),profile_sha256=sha(dib));prep['initial_HDD_sha256']=sha(dest/'disk.img');(dest/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8')
    print('Prepared',label,prep['initial_HDD_sha256'],flush=True)
assert sha(O/'fastload-controls/fixed-am386/disk.img')==sha(O/'fastload-controls/fixed-dlc/disk.img')
