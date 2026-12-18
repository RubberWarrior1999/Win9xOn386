from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');ns={};source=(T/'win9x-r6-full-boot.py').read_text().split('exec(compile(code,')[0];exec(compile(source,'construct-strict-boot-wrapper','exec'),ns)
code=ns['code'].replace("['graphics-selector','second-pass','second-pass/xadd','second-pass/bswap-caves']","['compact-imports-strict/GLU','second-pass/acpi-caves-v2','compact-imports/XADD','second-pass/bswap-caves']").replace('386-direct-kernel-lab/r6/graphics-selector','386-direct-kernel-lab/r6/compact-imports-strict/GLU').replace("O/'loadtest/BENCH.EXE'","O/'loadtest-strict/BENCH.EXE'")
exec(compile(code,'strict-GLU-real-Windows-boot','exec'),{'__name__':'strict_GLU_Windows_boot'})
