"""Automatic synthesis controls: fixtures, not claimed Windows instruction sites."""
import beam_superopt as B
import json
def main():
 fixtures=[('multiply-7-and-add',['imul eax,ebx,7','add eax,esi','cmp eax,16']),('XOR-cancellation',['mov eax,ebx','xor eax,0x12345678','xor eax,0x12345678','cmp eax,16']),('partial-register-zero-extension',['mov ax,bx','movzx eax,ax']),('word-shift-mask',['mov ax,bx','shl ax,2','shr ax,2','cmp ax,0']),('three-LEA-affine',['lea eax,[ebx+esi*2+1]','lea eax,[eax+4]','lea eax,[eax+8]']),('signed-binary-multiple-input',['imul ecx,edx,516','add ecx,eax','cmp ecx,0'])]
 rows=[]
 for name,text in fixtures:
  r=B.optimize([bytes(B.L.KS[32].asm(x)[0])for x in text],32,'386',{'beam_width':48,'max_expansions':40000,'seconds_per_window':10.,'search_seconds':3.,'proof_seconds':5.,'max_depth':8});r['fixture']=name;r['source_kind']='generated test fixture, not Windows site';rows.append(r);print(name,len(r['alternatives']),sum(a['proof'].get('equivalence')=='unsat'for a in r['alternatives']),flush=True)
 (B.O/'generated-examples.json').write_text(json.dumps({'examples':rows,'Windows_changes':0},indent=2))
if __name__=='__main__':main()
