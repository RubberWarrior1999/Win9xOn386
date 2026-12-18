from pathlib import Path
import json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r9-maximum-performance';CPUS=['386','dx2','dx4','am5x86','am5x86_160']
def norm(e,return_boundary=False):
 a=list(e);a[14]&=65535
 if return_boundary:a[1]=0 # New RET has a different valid internal PC.
 return a
def main():
 rows=[]
 for cpu in CPUS:
  r=json.loads((O/'return-fault-lab'/cpu/'results.json').read_text());assert r['status']==1 and not r['host_window_visible']and len(r['cases'])==24
  for n in range(0,24,2):
   a,b=r['cases'][n:n+2];af=norm(a['final_state']);bf=norm(b['final_state']);assert af==bf,(cpu,a['name'],'functional return state')
   faults_a=[e for e in a['events']if e[0]==14];faults_b=[e for e in b['events']if e[0]==14]
   if a['mode']==12:
    assert len(faults_a)==len(faults_b)==1
    assert faults_a[0][3]==faults_b[0][3]==0x90000
    assert norm(faults_a[0],True)==norm(faults_b[0],True),(cpu,a['name'],'required state at RET fault')
   if a['mode']==2:
    for case in [a,b]:assert len(case['events'])==1 and case['events'][0][5]&1 and case['events'][0][20]&1 and case['events'][0][2]&0x10000
   rows.append({'cpu':cpu,'component':a['family'],'test_mode':a['mode'],'normal_return_full_state_equal':True,'original_events':[e[0]for e in a['events']],'maximum_events':[e[0]for e in b['events']],'RET_fault_recovered':a['mode']==12,'accepted_debug_difference':len(a['events'])!=len(b['events']),'Windows_promotion':False})
 (O/'return-fault-verification-five-profiles.json').write_text(json.dumps({'paired_tests':len(rows),'cases':rows,'failures':[],'scope':'Closed standalone register components, immutable code, normal stack ABI and transparent private IDT recovery. Instruction-fetch faults and a not-present RET stack page tested separately. This is not proof of every Windows exception handler or installation stability.'},indent=2));print('Return/fetch/debug verification passed',len(rows),'paired cases',flush=True)
if __name__=='__main__':main()
