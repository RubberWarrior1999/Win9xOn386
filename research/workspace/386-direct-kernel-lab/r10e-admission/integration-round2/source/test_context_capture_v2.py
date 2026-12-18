from pathlib import Path
import ast,json
p=Path(__file__).with_name('capture_context_v2.py');t=ast.parse(p.read_text());f=next(n for n in t.body if isinstance(n,ast.FunctionDef)and n.name=='context_commands');ns={};exec(compile(ast.Module(body=[f],type_ignores=[]),str(p),'exec'),ns)
base={'ss_ar':0xf3,'esp':0xc55b7b42,'ebp':0x7b6a,'ss_base':0x637000,'cs_base':0x8029e540,'eip':0x1939}
a=ns['context_commands'](base);assert int(a[1].split()[1])==0x63eb42
b=ns['context_commands']({**base,'ss_ar':0xcf93,'ss_base':0});assert int(b[1].split()[1])==0xc55b7b42
c=ns['context_commands']({**base,'esp':0xdeadfff0});assert int(c[1].split()[2])==16
d=ns['context_commands']({**base,'ebp':8});assert int(d[2].split()[2])==56
(p.parents[1]/'context-capture-address-regression.json').write_text(json.dumps({'USE16_ESP_high_bits_ignored':True,'USE32_full_ESP_kept':True,'SP_end_does_not_wrap_read':True,'frame_prefix_wrap_bounded':True,'vectors':[a,b,c,d]},indent=2))
print('Four SS:SP capture regressions passed, including the actualUSE16counterexample.')
