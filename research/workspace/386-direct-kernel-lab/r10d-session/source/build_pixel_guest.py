from pathlib import Path
import sys,json,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10d-session';sys.path.insert(0,str(B/'source'));sys.path.insert(0,str(O/'source'))
import expanded_graphics_pixels as EXT
s=(B/'source/generated_matrix_builder.py').read_text();a=s.index(';O=Path(');b=s.index(';sys.path',a);s=s[:a]+';O=Path('+repr(str(O))+')'+s[b:]
s=s.replace('import matrix_guest_parts as MATRIX','import matrix_guest_corrected as MATRIX\nimport expanded_graphics_pixels as EXT',1)
s=s.replace('IDATA=0x3000;DATA=0x4000','IDATA=0x10000;DATA=0x12000',1).replace('ib=bytearray(2048)','ib=bytearray(8192)',1).replace('db=bytearray(0x8000)','db=bytearray(0x20000)',1)
needle="};ib=bytearray(8192)";assert needle in s;s=s.replace(needle,"};imports.pop('SETUPAPI.dll');imports.pop('ADVAPI32.dll');imports['GDI32.dll']+=EXT.APIS;imports['USER32.dll']+=EXT.USER_APIS;ib=bytearray(8192)",1)
a=s.index(' guid=d+0x3000;');b=s.index(" code +=[f'push {d+0x3500}'",a);s=s[:a]+s[b:]
s=s.replace(' MATRIX.initialize(db,d)',' MATRIX.initialize(db,d)\n EXT.initialize(db,d)',1)
s=s.replace('for phase in range(1,9):','for phase in range(1,13):',1).replace('rec=d+64+(phase-1)*24;','rec=d+64+(phase-1)*24 if phase<=8 else d+0xa00+(phase-9)*24;',1)
s=s.replace('  else:\n   count=12;','  elif phase==8:\n   count=12;',1)
needle="  code +=[call('GetTickCount'),f'mov [{rec+4}],eax'";assert needle in s;s=s.replace(needle,"  elif phase>=9:\n   code+=EXT.phase(phase,d,call,hdc,rec)\n\n"+needle,1)
s=s.replace("f'mov dword ptr [{d+12}],9'","f'mov dword ptr [{d+12}],13'",1)
s=s.replace("machine=bytes(ks.asm", "code+=EXT.helpers(d,call,hdc);machine=bytes(ks.asm",1).replace('assert len(machine)<0x2000','assert len(machine)<0xf000',1).replace("opt+52,0,0xc000,0x400,0","opt+52,0,0x32000,0x400,0",1).replace("guest=O/'guest-matrix'","guest=O/'guest-expanded-pixels'",1)
s=s.replace("machine=bytes(ks.asm", "(O/'guest-expanded-pixels').mkdir(exist_ok=True);(O/'guest-expanded-pixels/assembly-attempt.txt').write_text('\\n'.join(code),encoding='utf-8');machine=bytes(ks.asm",1)
(O/'source/generated_pixel_builder.py').write_text(s,encoding='utf-8')
exec(compile(s,'expanded-Win9x-graphics','exec'),dict(__name__='__main__',__file__=__file__))
r=json.loads((O/'guest-expanded-pixels/build.json').read_text());r.update(phases=12,legacy_phases_preserved=8,new={'9':'49 width/ROP/orientation cases, scalar CPU oracle','10':'6 clipped fills plus3 dual-render text cases','11':'16 screen round-trips at four64K bank boundaries, binary-colour oracle','12':'6 overlapped static-window repaints, scalar black/white oracle'},automatic_driver_or_registry_changes=False,signed_header_unchanged=True,new_records_offset=0xa00,extension_report='C:/R10DEXT.BIN',expected_extension_records=80,comparison='Exact BGR24 for every pixel in all80 complete128x64 surfaces; alpha ignored; comparator controls0,1,0,0; header64,record44');(O/'guest-expanded-pixels/build.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
