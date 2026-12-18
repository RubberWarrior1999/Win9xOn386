"""Real 86Box #PF frames and IRETD restart of the candidate USE16 block.

This is a private standalone fixture, not a Windows handler certification.
"""
from pathlib import Path
import sys,struct,json,shutil,hashlib
from vm_support import P,O,vm_module,memory
sys.path.insert(0,str(P.parent/'nt4-386-audit/tools/python'))
import keystone
K32=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);K16=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16)
MAIN=0x50000;MAIL=0x60000;IDT=0x70000;IDTR=0x6f000;PD=0x80000;PT=0x81000;BASE=0x10000
case=O/'block2194-fault-ROM-final-r2/386';assert not case.exists();case.mkdir(parents=True)
d=json.loads((O/'block2194-proof.json').read_text());image=bytearray(0x83000-BASE)
for at,k in [(0x10100,'old_hex'),(0x10140,'new_hex')]:
 raw=bytes.fromhex(d[k])+bytes.fromhex('66cb');image[at-BASE:at-BASE+len(raw)]=raw
image[0x200:0x208]=bytes.fromhex('9a942100001800c3')
struct.pack_into('<HI',image,IDTR-BASE,2047,IDT)
code=['cli','cld','mov ax,16','mov ds,ax','mov es,ax','mov ss,ax','mov esp,0x90000','mov al,0xff','out 0x21,al','out 0xa1,al',f'mov dword ptr [{MAIL}],0x30465057',f'mov dword ptr [{MAIL+4}],0',f'mov edi,{PD}','xor eax,eax','mov ecx,1024','rep stosd',f'mov dword ptr [{PD}],{PT|3}',f'mov edi,{PT}','mov eax,3','mov ecx,1024','identity:','stosd','add eax,4096','loop identity','mov eax,pf_handler',f'mov word ptr [{IDT+14*8}],ax',f'mov word ptr [{IDT+14*8+2}],8',f'mov word ptr [{IDT+14*8+4}],0x8e00','shr eax,16',f'mov word ptr [{IDT+14*8+6}],ax',f'lidt [{IDTR}]',f'mov eax,{PD}','mov cr3,eax','mov eax,cr0','or eax,0x80000000','mov cr0,eax']
tests=[]
for fault,csbase,page in [('fetch12',0x10e60,0x13000),('fetch28',0x10e50,0x13000),('data',0x10000,0x8000)]:
 for eax in [0x89abcdef,0xc9abcdef]:
  for variant in [0,1]:
   n=len(tests);record=MAIL+64+n*128;target=csbase+0x2194;tests.append({'fault':fault,'input_eax':eax,'variant':variant,'record':record,'CS_base':csbase,'physical_code_start':target,'expected_operand_address':0x8000})
   lo=65535|((csbase&65535)<<16);hi=((csbase>>16)&255)|(0x9a<<8)|((csbase>>24)<<24)
   code +=[f'mov dword ptr [{MAIL+8}],{record}',f'mov dword ptr [{record}],0',f'mov dword ptr [0x7db8],{lo}',f'mov dword ptr [0x7dbc],{hi}',f'mov esi,{0x10100+variant*0x40}',f'mov edi,{target}','mov ecx,31','rep movsb','mov dword ptr [0x8000],0x11223344',f'and dword ptr [{PT+(page>>12)*4}],0xfffffffe',f'mov eax,{PD}','mov cr3,eax','push 0x8d7','popfd',f'mov eax,{eax}','mov ecx,0x12345678','mov edx,0x98765432','mov ebx,0x10203040','mov ebp,0x7654801e','mov esi,0x55555555','mov edi,0xaaaaaaaa','call 0x10200','pushfd','pushad','mov esi,esp',f'mov edi,{record+68}','mov ecx,9','rep movsd','popad','popfd','mov eax,[0x8000]',f'mov [{record+64}],eax']
code +=[f'mov dword ptr [{MAIL+4}],1','done:','cli','hlt','jmp done','pf_handler:','pushad',f'mov edi,[{MAIL+8}]','inc dword ptr [edi]','mov eax,cr2','mov [edi+4],eax','push edi','add edi,8','lea esi,[esp+4]','mov ecx,12','rep movsd','mov eax,cr2','shr eax,12',f'or dword ptr [{PT}+eax*4],3',f'mov eax,{PD}','mov cr3,eax','pop edi','mov eax,[0x8000]','mov [edi+56],eax','popad','add esp,4','iretd']
code=[i.replace('rep movsd','rep movsd dword ptr es:[edi], dword ptr [esi]')for i in code]
(case/'assembly.txt').write_text(';\n'.join(code))
try:raw=bytes(K32.asm('; '.join(code),addr=MAIN)[0])
except Exception:
 for ins in code:
  try:K32.asm(ins,addr=MAIN)
  except keystone.KsError as ex:
   if ex.errno==keystone.KS_ERR_ASM_MNEMONICFAIL:print('Rejected mnemonic:',ins,flush=True)
 raise
assert len(raw)<MAIL-MAIN;image[MAIN-BASE:MAIN-BASE+len(raw)]=raw
payload=bytes(image);sectors=(len(payload)+511)//512;payload=payload.ljust(sectors*512,b'\0')
source=(P/'r6/source/win9x-r6-microbench.py').read_text();a=source.index('drive=0x7de0');b=source.index("src=R/'win98fe",a);loader=source[a:b];needle="struct.pack_into('<HI',boot,0x1c0,23,0x7da0)";assert needle in loader;loader=loader.replace(needle,"boot[0x1b8:0x1c0]=bytes.fromhex('ffff0000019a0000');struct.pack_into('<HI',boot,0x1c0,31,0x7da0)")
exec(compile(loader,'private-USE16-fault-loader','exec'),dict(case=case,payload=payload,sectors=sectors,MAIN=MAIN,K16=K16,struct=struct))
(case/'assembly.txt').write_text(';\n'.join(code));(case/'cases.json').write_text(json.dumps(tests,indent=2));cfg=(O/'USE16-timing/386/86box.cfg').read_text();(case/'86box.cfg').write_text(cfg);shutil.copytree(O/'USE16-timing/386/nvr',case/'nvr')
v=vm_module(False);v.launch(case,False);c=v.Client(case)
try:
 for n in range(100):
  c.command('step 500');head=memory(c,MAIL,64,'bus')
  if head[:4]==b'WPF0'and int.from_bytes(head[4:8],'little')==1:break
 else:raise AssertionError('Fault ROM did not finish')
 for t in tests:
  vals=list(struct.unpack('<32I',memory(c,t['record'],128,'bus')));t['raw_dwords']=vals;assert vals[0]==1,(t,vals);assert vals[1]==({'fetch12':[0x13002,0x13001],'fetch28':[0x13001,0x13000],'data':[0x8000,0x8000]}[t['fault']][t['variant']]);assert vals[14]==0x11223344;assert vals[16]==t['input_eax']
 for old,new in zip(tests[::2],tests[1::2]):
  aa=old['raw_dwords'];bb=new['raw_dwords'];assert aa[0]==bb[0] and aa[2:11]==bb[2:11],(old,new);assert (aa[12]&65535)==(bb[12]&65535)and aa[13:15]==bb[13:15],(old,new);assert aa[16:26]==bb[16:26],(old,new)
  expected_old={'fetch12':0x219e,'fetch28':0x21ad,'data':0x21ad}[old['fault']];expected_new={'fetch12':0x219d,'fetch28':0x21ac,'data':0x21ac}[old['fault']];assert aa[11]==expected_old and bb[11]==expected_new,(old,new)
 result={'tests':tests,'passed':True,'real_emulator_IDT_PF_frames':True,'baseline_emulator_sha256':hashlib.file_digest((P.parent/'86box-eisa-master-local/app/86Box-EISA-master.exe').open('rb'),'sha256').hexdigest(),'fault_pairs':6,'faults_retried':12,'host_window_visible':False,'Windows_handler_certification':False,'scope':'86Box Am386 protected USE16 code, real non-present code/data PTEs, 32-bit IDT #PF gate, saved hardware error/EIP/CS/EFLAGS plus PUSHAD, page repair and IRETD retry. Restart EIP and the exact instruction-fetch CR2 move with the new encoding inside the same code page; operand CR2 is unchanged; all compared registers/flags, CR2/error, pre-store data and final data match.'};(case/'results.json').write_text(json.dumps(result,indent=2));print('Actual #PF ROM: six equivalent old/new fault frames and 12 IRETD retries passed',flush=True)
finally:
 try:c.command('screenshot '+str(case/'last.png'));c.command('quit')
 except Exception:pass
 c.close()
