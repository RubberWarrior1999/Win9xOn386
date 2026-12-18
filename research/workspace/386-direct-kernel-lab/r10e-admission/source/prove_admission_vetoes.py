"""Concrete counterexamples to weaker contracts, not new replacement patterns."""
from common import *
import sys,types
sys.path.insert(0,str(B/'source'));s=(D/'source/model_review.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");m=types.ModuleType('e_veto_model');exec(compile(s,'e-veto-model','exec'),m.__dict__)
r=m.check('26890783c704','ab',32,[]);assert r['preconditions']=='sat' and r['normal_exit']=='sat'
write('template-only-STOS-flag-veto.json',{'normal_model_counterexample':r,'decision':'REJECT_UNCONDITIONAL_TEMPLATE_ONLY_EQUIVALENCE_CLAIM','scope':'Recipe0 alone, without the following flag-killing instructions. This is NOT a counterexample to the five longer locally proved pairs, nor proof that this exact flag-consumer path is reachable in Windows.','simple_witness':{'DF':0,'EDI':0x10000,'incoming_ZF':1,'old_after_ADD_EDI4_ZF':0,'new_after_STOSD_ZF':1,'memory_address_width_and_value_equal':True},'why_full_context_required':'A later JZ could distinguish the fragment exits unless context proves the flags dead or overwritten. All five selected longer proofs already include their own flag convergence.'})
checkpoint('bare-template-flag-contract-rejected');print('Concrete flag counterexample retained for unqualified bare-template replacement.',flush=True)
