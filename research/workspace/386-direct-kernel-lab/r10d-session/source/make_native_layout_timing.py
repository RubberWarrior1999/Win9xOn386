"""Place body instructions at native NE alignments; seed registers in USE32 caller.

The earlier wrapper measurements remain valid for their different placement.
"""
from pathlib import Path
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r10d-session')
s=(P/'source/timing_supplement.py').read_text().replace("O/'timing-supplement'/cpu","O/'timing-native-layout'/cpu").replace('MAIN=0x50000','MAIN=0x30000')
old='668bf06681e6000000e06681fe000000c0';short='66be000000e06621c66681fe000000c0';exact='66c7c6000000e06621c66681fe000000c0';neg='f7d86bc00603f0'
pairs=[('AA_2194',16,old,old),('2194_compact16',16,old,short),('2194_exact17_C7',16,old,exact),('AA_NEG_09C3',16,neg,neg),('NEG_compact_minus6',16,neg,'6bc0fa03f0'),('NEG_fast_ADD_LEA',16,neg,'f7d801c0678d044003f0')]
s='\n'.join('PAIRS='+repr(pairs) if l.startswith('PAIRS=') else l for l in s.splitlines())+'\n'
needle='def run(cpu):';helpers="""INPUTS=['mov eax,0x89abcdef','mov esi,0x80000','mov edi,0x82003','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov ebx,0x1234ffff','mov ebp,0x1337fffe']
def invoke(mode,target):
 return [f'call {target}'] if mode==32 else ['.byte '+','.join(hex(x) for x in b'\\x9a'+struct.pack('<IH',target-BASE,24))]
"""
s=s.replace(needle,helpers+needle,1)
s=s.replace(' for k,(name,mode,old,new) in enumerate(PAIRS):',' for k,(name,mode,old,new) in enumerate(PAIRS):\n  target=DEST+(3 if "NEG" in name else 0)')
a=s.index('    lines=[]');b=s.index('\n    functions[k,unroll,variant]',a)
s=s[:a]+"    body=bytes.fromhex(raw)+(b'\\xc3' if mode==32 else b'\\x66\\xcb')"+s[b:]
s=s.replace("f'mov edi,{DEST}'","f'mov edi,{target}'")
call="([f'call {DEST}'] if mode==32 else ['.byte 0x9a,0x00,0x10,0x00,0x00,0x18,0x00'])"
assert s.count(call)==2;s=s.replace(call,'invoke(mode,target)')
s=s.replace(']+invoke(mode,target)*2+[',']+(INPUTS+invoke(mode,target))*2+[')
assert 'code+=invoke(mode,target)' in s;s=s.replace('code+=invoke(mode,target)','code+=(INPUTS+invoke(mode,target))*unroll')
s=s.replace("'case':name,'mode':mode,'unroll':unroll,'trial':trial", "'case':name,'mode':mode,'unroll':unroll,'body_address':target,'body_alignment_mod16':target&15,'trial':trial")
s=s.replace("'same_execution_address':DEST", "'same_execution_address_by_case':{name:DEST+(3 if 'NEG' in name else 0) for name,mode,old,new in PAIRS},'register_preparation':'USE32 caller, outside actual USE16 body; identical in both variants'")
s=s.replace("'alignment':'aligned cases EDI82000h; other cases EDI82003h'","'alignment':'DIBENG2194 body mod16=0; NEG09C3 body mod16=3; no executed padding'")
dest=P/'source/timing_native_layout.py';dest.write_text(s);compile(s,str(dest),'exec');print('Prepared native-alignment same-address timing generator',flush=True)
