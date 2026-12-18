"""Native USE16 execution of actual DIBENG candidate bytes, common far-call harness."""
import full_ssa as S
import json,sys
P=S.P;R=S.O;cpu=sys.argv[1];source=(S.R8/'source/lea67_timing.py').read_text(encoding='utf-8')
needle="at=0x100+k*0x80+v*0x40;code=bytes.fromhex(raw)+b'\\xc3';image[at:at+len(code)]=code"
assert needle in source
source=source.replace(needle,"at=0x100+k*0x80+v*0x40;body=bytes.fromhex(raw)+b'\\x66\\xcb';code=b'\\x9a'+struct.pack('<IH',at+16,24)+b'\\xc3'+bytes(8)+body;image[at:at+len(code)]=code")
source=source.replace('source[a:z]','loader16(source[a:z])')
def loader16(chunk):
 old="struct.pack_into('<HI',boot,0x1c0,23,0x7da0)";assert old in chunk
 return chunk.replace(old,"boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<HI',boot,0x1c0,31,0x7da0)")
ns={'__name__':'DIBENG_USE16_benchmark','__file__':__file__,'loader16':loader16};exec(compile(source,'DIBENG-USE16-private-harness','exec'),ns);ns['O']=R/'dibeng-use16-timing';ns['O'].mkdir(exist_ok=True);ns['PROFILES']['am5x86_160']=('am5x86',160000000,4,'486sp3c')
original='668bf06681e6000000e06681fe000000c0';alternative='66be000000e06621c66681fe000000c0';ns['PAIRS']=[('DIBENG-mask-order-USE16',original,alternative,0x89abcdef)];ns['CUSTOM_SCOPE']='Exact DIBENG segment3 USE16 candidate bodies with 32-bit operands, executed in a real D=0 code segment, base 0x10000, limit 0xffff. Identical USE32 loop calls a common far-call stub (selector 0x18); USE16 body returns with operand-size32 RETF, then common near RET. Padding is never executed. No CPU selection is added to the candidate. PIT measures this whole common harness in pinned 86Box, not physical hardware or Windows throughput.';ns['CUSTOM_COSTS']={'DIBENG-mask-order-USE16':{'old':6,'new':6,'scope':'Intel 80386 MOV+AND+CMP execution sums; prefixes/fetch and common far-call wrapper are measured separately.'}};ns['run'](cpu)
p=ns['O']/cpu/'results.json';j=json.loads(p.read_text());boot=(p.parent/'micro.img').read_bytes()[:512];assert boot[0x1b8:0x1c0]==bytes.fromhex('ffff0000019a0000')and int.from_bytes(boot[0x1c0:0x1c2],'little')==31;j['execution_context']={'body_mode':16,'operand_width':32,'CS_selector':24,'CS_base':65536,'CS_limit':65535,'CS_D':0,'common_far_call_stub':True,'body_sizes':[17,16],'execution_frequency_in_Windows':None,'integration_approved':False};p.write_text(json.dumps(j,indent=2));print('USE16 descriptor and layout checks passed',cpu,flush=True)
