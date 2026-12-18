from pathlib import Path
ROOT=Path(__file__).resolve().parent;AUDIT=ROOT.parent/'386-cpu-identification-audit';OUT=ROOT/'cpu-detection'
source=(AUDIT/'inspect_sysdm_ne98.py').read_text()
source=source.replace("b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()","b=(OUT/'original/sysdm.cpl').read_bytes()")
for name in ('sysdm-ne-metadata.json','sysdm-references.txt','sysdm-strings.json'):source=source.replace("root/'98fe/"+name+"'","OUT/'"+name+"'")
source=source.replace("print('\\n'.join(lines))","print('SE NE imports, segments, relocations and resource strings written')")
exec(compile(source,'SE NE inspector','exec'),{'__file__':str(AUDIT/'inspect_sysdm_ne98.py'),'OUT':OUT})
source=(AUDIT/'dump_sysdm_cpu98.py').read_text()
source=source.replace("root/'98fe/sysdm-ne-metadata.json'","OUT/'sysdm-ne-metadata.json'").replace("root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL'","OUT/'original/sysdm.cpl'").replace("root/'98fe/sysdm-cpu-code.txt'","OUT/'sysdm-cpu-code.txt'")
exec(compile(source,'SE NE CPU disassembly','exec'),{'__file__':str(AUDIT/'dump_sysdm_cpu98.py'),'OUT':OUT})
