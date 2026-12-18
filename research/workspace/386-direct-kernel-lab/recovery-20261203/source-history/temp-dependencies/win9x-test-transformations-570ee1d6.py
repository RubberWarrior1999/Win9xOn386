from pathlib import Path
import importlib.util,json,random
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r2'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
defs={'__file__':str(Path(__file__).with_name('win9x-build-pe-r2.py')),'__name__':'builder_definitions'}
exec(Path(defs['__file__']).read_text().split('for row in decisions:')[0],defs)
s=importlib.util.spec_from_file_location('classifier',Path(__file__).with_name('win9x-classify-candidates.py'));c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
ops=['inc edx','dec edx','add edx,7','sub edx,7','and edx,0xffffffdf','or edx,0x20','xor edx,0x20','not edx','neg edx','bts edx,5','btr edx,5','btc edx,5']
rng=random.Random(386);values=[0,1,2,3,0xf,0x10,0x1f,0x20,0x21,0x7fffffff,0x80000000,0xffffffff]+[rng.getrandbits(32)for _ in range(128)]
restore='push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;ret'
rows=[]
for op in ops:
 source=lab.asm('retry:mov edx,eax;'+op+';lock cmpxchg dword ptr [ecx],edx;jne retry;ret',0x100000)
 loop={'transformation':op,'memory':'dword ptr [ecx]','desired':'edx'}
 update=defs['locked_transform'](loop)
 new=lab.asm('pushfd;cli;mov eax,[ecx];mov edx,eax;'+op+';'+update+';cmp eax,eax;'+restore,0x100000)
 a=lab.engine(source,0x100000,0x110000);b=lab.engine(new,0x100000,0x110000)
 count=0
 for old in values:
  for flags in [0x2,0x202,0xcd7,0xed7]:
   # EAX deliberately disagrees with memory. The original CAS retries and
   # recalculates the transformation; the protected fallback reloads it.
   x=lab.execute(a,0x100000,0x110000,old,0x12345678,old^0x4567,flags)
   y=lab.execute(b,0x100000,0x110000,old,0x12345678,old^0x4567,flags)
   assert x==y,(op,old,flags,x,y);count+=1
 rows.append({'transformation':op,'locked_instruction':update,'comparisons':count,'synthetic_only':True,'native_hex':source.hex(),'fallback_hex':new.hex()})
class Proxy:
 def __init__(self,code):self.code=code
 def get_data(self,at,size):return self.code[at:at+size]
rejects=[]
for name,assembly in [('reset_expected_value','retry:mov eax,0;cmpxchg [ecx],edx;jne retry;ret'),
                      ('variable_bit_index','retry:mov edx,eax;bts edx,ebx;cmpxchg [ecx],edx;jne retry;ret'),
                      ('conditional_single_CAS','cmpxchg [ecx],edx;ret')]:
 code=lab.asm(assembly,0);i=next(x for x in lab.MD.disasm(code,0)if 'cmpxchg'in x.mnemonic)
 result=c.classify_loop(Proxy(code),i)
 assert result['kind']not in ['fixed-exchange-XCHG','atomic-bts'],(name,result)
 rejects.append({'case':name,'classification':result})
native=lab.asm('mov eax,0;cmpxchg [ecx],edx;ret',0x100000)
wrong=lab.asm('mov eax,edx;xchg [ecx],eax;ret',0x100000)
a=lab.engine(native,0x100000,0x110000);b=lab.engine(wrong,0x100000,0x110000)
x=lab.execute(a,0x100000,0x110000,2,7,0,0x202);y=lab.execute(b,0x100000,0x110000,2,7,0,0x202)
assert x[2]!=y[2]
report={'synthetic_transformation_comparisons':sum(x['comparisons']for x in rows),'rows':rows,'unsafe_cases_rejected':rejects,
        'conditional_CAS_counterexample':{'memory_before':2,'expected':0,'desired':7,'native_memory':x[2].hex(),'incorrect_XCHG_memory':y[2].hex()},
        'scope':'Tests of transformation templates and rejection rules, not counts of modified Windows instructions or discovered OS sites. CLI variants assume ordinary RAM, one CPU and maskable-interrupt exclusion.'}
(O/'transformation-template-tests.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'template_comparisons':report['synthetic_transformation_comparisons'],'rejected_unsafe_examples':len(rejects)}),flush=True)
