"""Classify the remaining abstract countermodel; not a new admission test."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_registry_output_dominance_r5.py').read_text();prefix=w[:w.index("exec(compile(s,'registry-output-with-conditional-helper-nonretention-r5'")]
ns={'__file__':str(__file__),'__name__':'prepare_r5_only'};exec(compile(prefix,'prepare-abstract-countermodel-source','exec'),ns);s=ns['s']
needle='calls=[];status_writes=[];unsupported=[]'
new="""original_rule=fp.rule
rule_sequence=0

def named_rule(head,body=None):
 global rule_sequence
 rule_sequence+=1
 original_rule(head,body,name='pc_'+format(globals().get('a',0),'x')+'_rule_'+str(rule_sequence))
fp.rule=named_rule
fp.set(**{'xform.inline_eager':False,'xform.inline_linear':False})
calls=[];status_writes=[];unsupported=[]"""
assert s.count(needle)==1;s=s.replace(needle,new)
s=s.replace('output-dominance-r5.smt2','output-dominance-r6.smt2').replace('output-dominance-r5.json','output-dominance-r6.json')
needle="if answer=='sat':out['answer_excerpt']=str(fp.get_answer())[:16000]";assert s.count(needle)==1
s=s.replace(needle,needle+"\nif answer=='sat':out['rule_trace']=fp.get_rule_names_along_trace()")
exec(compile(s,'trace-abstract-registry-countermodel-r6','exec'),{'__file__':str(__file__),'__name__':'registry_countermodel_r6'})
