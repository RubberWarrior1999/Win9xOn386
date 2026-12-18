from pathlib import Path
import matrix_guest_parts as MATRIX
O=Path(__file__).resolve().parent.parent
s=(O/'source/generated_signed_builder.py').read_text(encoding='utf-8')
s=s.replace('import keystone','import keystone\nimport matrix_guest_parts as MATRIX',1)
s=s.replace("'KERNEL32.dll':['GetSystemInfo'","'KERNEL32.dll':['FlushFileBuffers','GetSystemInfo'",1)
s=s.replace("'GDI32.dll':['GetDeviceCaps'","'GDI32.dll':['GdiFlush','StretchBlt','GetDeviceCaps'",1)
s=s.replace('db=bytearray(0x4000)','db=bytearray(0x8000)',1)
needle=' # Header: magic,version,phase,command,done,API_errors,cookie; phase records'
assert needle in s;s=s.replace(needle,' MATRIX.initialize(db,d)\n'+needle,1)
needle='  elif phase==5:'
assert needle in s;s=s.replace(needle,'   if phase==4:code+=MATRIX.code(d,call,hdc,rec)\n'+needle,1)
s=s.replace("struct.pack_into('<4I',headers,opt+52,0,0x8000,0x400,0)","struct.pack_into('<4I',headers,opt+52,0,0xc000,0x400,0)",1)
s=s.replace("guest=O/'guest-signed'","guest=O/'guest-matrix'",1)
(O/'source/generated_matrix_builder.py').write_text(s,encoding='utf-8')
exec(compile(s,'DIB-cross-format-matrix','exec'),dict(__name__='__main__',__file__=__file__))
import json,hashlib
p=O/'guest-matrix/build.json';r=json.loads(p.read_text());r.update(matrix={'formats':MATRIX.FORMATS,'pairs':49,'operations_per_pair':['BitBlt SRCCOPY','StretchBlt SRCCOPY mirroredX/Y'],'report_file':'C:/R10MATRX.BIN','report_contains_run_id':True,'row_bytes':32,'fields':['source_format','destination_format','BitBlt_result','StretchBlt_result','pixel00','pixel1616','canonical_pixel_DWORD_hash','API_errors'],'hash_masks_unused_RGB32_alpha_and_RGB555_top_bits':True},phase4='8 DIB8 operations plus49 format pairs,98 additional raster operations',measurement='Per-run files are extracted only after the private VM closes; host discovery never assumes data pages physically contiguous.');p.write_text(json.dumps(r,indent=2),encoding='utf-8')
