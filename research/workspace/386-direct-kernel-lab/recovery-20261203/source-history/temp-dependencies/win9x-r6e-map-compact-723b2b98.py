from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-map-compact.py').read_text()
s=s.replace("for row in json.loads((P/'compact-imports'/label/'build.json').read_text()):","for row in json.loads((P/('compact-imports-strict'if label=='GLU'else'compact-imports')/label/'build.json').read_text()):")
exec(compile(s.replace('R6d','R6e'),'strict-final-metadata-map','exec'),{'__name__':'strict_metadata_map'})
target=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab\r6\space-map-final\MAP-ES.md');text=target.read_text(encoding='utf-8').replace('| System | Module | Earlier selector padding | Reused initializer bytes | Remaining selected arena | DLL file bytes reclaimed |','| Sistema | Módulo | Relleno anterior de selectores | Bytes reutilizados | Reserva seleccionada restante | Bytes DLL recuperados |');target.write_text(text,encoding='utf-8')
