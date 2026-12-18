import full_ssa as S
import continuation_liveness as V
import json
K=S.L.KS[32]
def a(s):return bytes(K.asm(s)[0])
def obs(texts):return V.live([(0x1000+n*16,a(t))for n,t in enumerate(texts)],32)
def main():
 rows=[];o=obs(['movzx eax,ax']);assert o['register_masks']['eax']==0xffff;pr=S.compare([a('mov ax,bx')],[a('mov eax,ebx')],32,live_register_masks=o['register_masks'],live_flags=o['flags']);assert pr['equivalence']=='unsat';rows.append({'name':'partial-high-half-overwrite-after-word-copy','observation':o,'proof':pr})
 o=obs(['inc edx']);assert 'CF'in o['flags'];o2=obs(['test eax,eax']);assert 'AF'in o2['flags'];rows.append({'name':'INC-keeps-CF-and-TEST-does-not-certify-AF-dead','observations':[o,o2]})
 o=obs(['mov esp,0x90000']);assert o['register_masks']['esp']==0xffffffff
 o=obs(['mov edx,0','cmp eax,0']);assert o['register_masks']['edx']==0 and not o['flags'];pr=S.compare([a('mul ebx')],[a('imul eax,ebx')],32,live_register_masks=o['register_masks'],live_flags=o['flags']);assert pr['equivalence']=='unsat';rows.append({'name':'full-product-model-before-proved-high-half-kill','observation':o,'proof':pr})
 o=obs(['mov eax,dword ptr [esi]','mov edx,0']);assert o['register_masks']['edx']==0xffffffff;rows.append({'name':'memory-observation-before-overwrite-stops-dead-value-proof','observation':o})
 for text in['mov ds,ax','mov eax,cr0']:
  try:S.evaluate([a(text)],32);raise AssertionError('Must not silently model non-GPR state as a no-op')
  except ValueError:pass
 (S.O/'liveness-tests.json').write_text(json.dumps({'tests':rows,'failures':[],'scope':'Dataflow kill witnesses do not certify instruction-fetch residency or external exception handlers. Those remain independent mandatory gates.'},indent=2));print('Liveness/architectural-barrier regressions passed',len(rows),flush=True)
if __name__=='__main__':main()
