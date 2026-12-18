from lab import *
s=(O/'source/generated_context_builder.py').read_text(encoding='utf-8')
needle="call('VirtualLock'),call('GetTickCount')";assert needle in s
sealcode="call('VirtualLock'),f'mov [{d+0x3e4}],eax'"
for j,key in enumerate([0x9e3779b9,0xa5d6c3f1,0x13579bdf,0xc001d00d]):
    sealcode+=",f'mov eax,[{d+"+str(0x3c0+4*j)+"}]','xor eax,"+str(key)+"',f'mov [{d+"+str(0x3d0+4*j)+"}],eax'"
sealcode+=",call('GetTickCount')";s=s.replace(needle,sealcode,1)
needle="wait+':',f'cmp dword ptr [{d+16}],{phase}'";assert needle in s
s=s.replace(needle,"wait+':',f'inc dword ptr [{d+0x3e0}]',f'cmp dword ptr [{d+16}],{phase}'",1)
s=s.replace("'forever:','push 100'","'forever:',f'inc dword ptr [{d+0x3e0}]','push 100'",1)
s=s.replace("guest=O/'guest-context'","guest=O/'guest-signed'")
(O/'source/generated_signed_builder.py').write_text(s,encoding='utf-8');exec(compile(s,'runtime-sealed-benchmark','exec'),dict(__name__='__main__',__file__=__file__))
