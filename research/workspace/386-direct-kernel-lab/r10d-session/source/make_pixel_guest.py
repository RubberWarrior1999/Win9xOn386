"""Exact BGR pixel comparisons with native positive/negative comparator controls."""
from pathlib import Path
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r10d-session')
s=(P/'source/expanded_graphics.py').read_text().replace("b'R10DEXT\\0'","b'R10DPX2\\0'").replace("db,0xb01c,40","db,0xb01c,44")
s=s.replace("'file','written']","'file','written','mismatch']").replace("'errors','oracle']","'errors','oracle','mismatch']")
s=s.replace("'imul eax,eax,40'","'imul eax,eax,44'").replace('d+0xb020','d+0xb040').replace("'add eax,32'","'add eax,64'")
s=s.replace("out+=['call ex_setup']","out+=['call ex_setup','call ex_pixel_selftest']",1)
needle="f'cmp eax,[{v[\"actual\"]}]','je ex_hash_ok'"
replacement="f'mov esi,[{v[\"tbits\"]}]',f'mov edi,{e}','call ex_pixel_compare',f'mov [{v[\"mismatch\"]}],ebx',f'mov eax,[{v[\"expected\"]}]',f'cmp eax,[{v[\"actual\"]}]','je ex_hash_ok'"
assert needle in s;s=s.replace(needle,replacement,1)
needle="    return ['rep movsd dword ptr"
extra='''    out+=['ex_pixel_compare:','xor ebx,ebx',f'mov ecx,{PIXELS}','ex_pixel_loop:','mov eax,[esi]','xor eax,[edi]','and eax,0xffffff','jz ex_pixel_equal','inc ebx','ex_pixel_equal:','add esi,4','add edi,4','dec ecx','jnz ex_pixel_loop','ret','ex_pixel_selftest:','pushad','call ex_prepare']
    for index,mutation,expected in [(0,None,0),(1,1,1),(2,1,0),(3,0xff000000,0)]:
        if mutation is not None:out +=[f'mov esi,[{v["tbits"]}]',f'xor dword ptr [esi],{mutation}']
        out +=[f'mov esi,[{v["tbits"]}]',f'mov edi,{e}','call ex_pixel_compare',f'mov [{d+0xb020+index*4}],ebx',f'cmp ebx,{expected}','jne ex_pixel_selftest_bad']
    out +=[f'mov esi,[{v["tbits"]}]','xor dword ptr [esi],0xff000000',f'mov dword ptr [{d+0xb030}],{PIXELS}',f'mov dword ptr [{d+0xb034}],0xffffff',f'mov dword ptr [{d+0xb038}],1','popad','ret','ex_pixel_selftest_bad:',f'inc dword ptr [{d+24}]',f'mov dword ptr [{d+0xb038}],2','popad','ret']
'''
assert needle in s;s=s.replace(needle,extra+needle,1);module=P/'source/expanded_graphics_pixels.py';module.write_text(s);compile(s,str(module),'exec')
b=(P/'source/build_expanded_guest.py').read_text().replace('import expanded_graphics as EXT','import expanded_graphics_pixels as EXT').replace('guest-expanded','guest-expanded-pixels').replace('generated_expanded_builder.py','generated_pixel_builder.py')
b=b.replace("expected_extension_records=80","expected_extension_records=80,comparison='Exact BGR24 for every pixel in all80 complete128x64 surfaces; alpha ignored; comparator controls0,1,0,0; header64,record44'")
dest=P/'source/build_pixel_guest.py';dest.write_text(b);compile(b,str(dest),'exec');print('Prepared exact-pixel guest builder',flush=True)
