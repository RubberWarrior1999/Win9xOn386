from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-microbench.py').read_text()
s=s.replace("O=P/'r6/second-pass/microbench'","O=P/'r6/second-pass/acpi-caves-v2/microbench'")
s=s.replace("P/'r6/second-pass/build.json'","P/'r6/second-pass/acpi-caves-v2/build.json'")
exec(compile(s,'ACPI-no-growth-initializer-Am386-timing','exec'),globals())
