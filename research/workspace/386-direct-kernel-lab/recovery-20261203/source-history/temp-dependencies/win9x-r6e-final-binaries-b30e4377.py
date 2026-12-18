from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-final-binary-test.py').read_text().replace("['graphics-selector','second-pass/acpi-caves-v2','second-pass/xadd','second-pass/bswap-caves']","['compact-imports-strict/GLU','second-pass/acpi-caves-v2','compact-imports/XADD','second-pass/bswap-caves']").replace("O/'final-binary-validation.json'","O/'final-binary-validation-R6e.json'")
exec(compile(s,'R6e-final-binary-structure-check','exec'),{'__name__':'strict_final_binary_checks'})
