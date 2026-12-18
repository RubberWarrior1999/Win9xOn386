"""All nine exact alternatives in protected USE16, identical far-call harness."""
from pathlib import Path
import sys,json,struct
import vm_support
P=Path(r'C:\Users\user\Downloads/386-direct-kernel-lab');O=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10-reproduction-proofcheck-permanent');sys.path.insert(0,str(P/'r9-maximum-performance/source'));import full_ssa as S
source=(P/'r8-prefix-movzx/source/lea67_timing.py').read_text(encoding='utf-8');needle="at=0x100+k*0x80+v*0x40;code=bytes.fromhex(raw)+b'\\xc3';image[at:at+len(code)]=code";assert needle in source
source=source.replace(needle,"at=0x100+k*0x80+v*0x40;body=bytes.fromhex(raw)+b'\\x66\\xcb';assert len(body)+16<=0x40;code=b'\\x9a'+struct.pack('<IH',at+16,24)+b'\\xc3'+bytes(8)+body;image[at:at+len(code)]=code")
source=source.replace('source[a:z]','loader16(source[a:z])').replace(';payload=image.ljust',";assert len(machinecode)<MAIL-MAIN,'Code must not overwrite mailbox';payload=image.ljust")
def loader16(chunk):
 needle="struct.pack_into('<HI',boot,0x1c0,23,0x7da0)";assert needle in chunk
 return chunk.replace(needle,"boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<HI',boot,0x1c0,31,0x7da0)")
ns={'__name__':'R10_USE16_sequence_timing','__file__':__file__,'loader16':loader16};exec(compile(source,'R10-USE16-private-harness','exec'),ns);ns['O']=O/'USE16-timing';ns['O'].mkdir(exist_ok=True);ns['PROFILES']['am5x86_160']=('am5x86',160000000,4,'486sp3c');pairs=[];rows=json.loads((O/'priority-catalogue.json').read_text())['distinct_sequences']
inputs=[0x89abcdef,0,0,0x1234ffff,0x90000,0x1337fffe,0x87650001,1]
for row in rows:
 parts=[bytes.fromhex(x)for x in row['original_parts']];expr=S.evaluate(parts,16)['registers'][0];v=S.z3.simplify(S.z3.substitute(expr,*[(S.z3.BitVec(k,32),S.z3.BitVecVal(x,32))for k,x in zip(S.A.REG,inputs)]));assert S.z3.is_bv_value(v);pairs.append((row['id'],''.join(row['original_parts']),''.join(row['alternative_parts']),v.as_long()))
ns['PAIRS']=pairs;ns['CUSTOM_SCOPE']='Exact 22-record priority catalogue deduplicated into nine sequences, all in native protected USE16 (CS.D=0) with 16/32-bit operands and actual 0x67 encodings. Identical USE32 loop/far-call stub/operand-size32 RETF/nearRET overhead. No padding executes. Upper halves are nonzero; GDI reads the loop DI and checksum uses the last call DI=1. Complete GPR and flags were separately proved and machine-tested. PIT models 86Box, not physical hardware or Windows throughput.';ns['CUSTOM_COSTS']={row['id']:{'scope':'Whole-sequence PIT only; theoretical and per-instruction estimates are not substituted for measurement.'}for row in rows};ns['run'](sys.argv[1]);p=ns['O']/sys.argv[1]/'results.json';j=json.loads(p.read_text());boot=(p.parent/'micro.img').read_bytes()[:512];assert boot[0x1b8:0x1c0]==bytes.fromhex('ffff0000019a0000');j['execution_context']={'mode':16,'CS_D':0,'CS_base':65536,'CS_limit':65535,'original_and_new_bodies_not_transcoded':True,'no_CPU_selector_in_operation':True};p.write_text(json.dumps(j,indent=2),encoding='utf-8')
