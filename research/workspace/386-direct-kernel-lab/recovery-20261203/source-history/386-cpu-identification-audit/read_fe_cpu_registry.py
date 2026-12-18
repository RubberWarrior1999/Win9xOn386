"""Extract CPU registry records from FE FAT16 disk; never writes the disk."""
from pathlib import Path
import sys,json,io,contextlib,struct,re
root=Path(__file__).resolve().parent
audit=root.parent/'winme-386-audit'
label=sys.argv[1] if len(sys.argv)>1 else ''
assert re.fullmatch('[a-z0-9-]*',label)
suffix='-'+label if label else ''
out=root/('98fe/registry-snapshot'+suffix)
source=(audit/'extract_boot_files.py').read_text()
source=source.replace("root / 'reports/install-386-v2/boot-failure/installed'",'Path('+repr(str(out))+')')
source=source.replace("root/'vm/install-386-v2/disk.img'",'Path('+repr(str(root.parent/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/disk.img'))+')')
source=source.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
start=source.index("elif e['name'] in [");end=source.index(']:',start)
source=source[:start]+"elif e['name'] in ['SYSTEM.DAT','USER.DAT']"+source[end+1:]
with contextlib.redirect_stdout(io.StringIO()):exec(compile(source,'extract-registry','exec'),{'__file__':str(audit/'extract_boot_files.py')})
sys.path.insert(0,str(audit))
from read_creg70 import parse
selected=[]
for key,values in parse(out/'WINDOWS/SYSTEM.DAT'):
    if 'centralprocessor' not in key.lower():continue
    selected.append({'key':key,'values':[{'name':vn,'kind':kind,'value':data.rstrip(b'\0').decode('cp1252') if kind==1 else data.hex()} for vn,kind,data in values]})
(root/('98fe/cpu-registry'+suffix+'.json')).write_text(json.dumps(selected,indent=2))
print(json.dumps(selected,indent=2))

# Resolve the original Win16 kernel ordinal names, where available.
b=(root/'98fe/installed/WINDOWS/SYSTEM/KRNL386.EXE').read_bytes()
ne=struct.unpack_from('<I',b,60)[0];names={}
for at in [ne+struct.unpack_from('<H',b,ne+0x26)[0],struct.unpack_from('<I',b,ne+0x2c)[0]]:
    while b[at]:
        length=b[at];name=b[at+1:at+1+length].decode('cp1252');ordinal=struct.unpack_from('<H',b,at+1+length)[0]
        names[ordinal]=name;at+=length+3
print({idx:names.get(idx) for idx in [88,89,90,132,217,218,219,220,225,226]})
(root/'98fe/kernel-ordinal-names.json').write_text(json.dumps(names,indent=2))
