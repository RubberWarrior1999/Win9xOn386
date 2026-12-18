from pathlib import Path
import sys,json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';sys.path.insert(0,str(B/'source'))
import recipe_superopt as R
R.F=O/'proofs';R.F.mkdir(exist_ok=True);R.S.O=O
a=bytes.fromhex('8d7f03268947fd83ef0483c608');b=bytes.fromhex('8d7f038d7ffdab8d7f0383c608')
r=R.compare(a,b,[R.z3.Bool('initial_DF')],'biased-store-with-full-pointer-restore')
assert r['proofs'][0]['result']=='unsat' and r['proofs'][1]['result']=='sat'
r.update(original_and_alternative_exact13_bytes=True,ordinary_exit_equivalent=True,EDI_relation_at_operand_fault='alternative_EDI = original_EDI -3 modulo2^32',strict_fault_context_equivalent=False,Performance_profile_approval=False,reason='Register relation could be compatible with a transparent page mapper, but actual handler dependence and restart contract are not yet proved; no Windows replacement is applied.')
(O/'biased-store-proof.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print('Exact13-byte biased-store hypothesis: normal exit UNSAT, raw fault context SAT; remains unapproved',flush=True)
a=bytes.fromhex('268947fd83ef0483c608');b=bytes.fromhex('8d7ffdab8d7f0383c608')
t=R.compare(a,b,[R.z3.Bool('initial_DF')],'biased-store-exact10')
assert t['proofs'][0]['result']=='unsat' and t['proofs'][1]['result']=='sat'
t.update(normal_exit_equivalent=True,strict_fault_context_equivalent=False,Performance_profile_approval=False,register_relation_at_store='new_EDI = old_EDI -3',memory_width_and_effective_address_same=True)
(O/'biased-store-exact10-proof.json').write_text(json.dumps(t,indent=2),encoding='utf-8')
