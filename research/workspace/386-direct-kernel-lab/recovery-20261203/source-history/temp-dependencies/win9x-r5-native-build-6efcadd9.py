from pathlib import Path
import json,struct,importlib.util,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
sys.path.insert(0,str(R/'386-cpuid-dispatch-v2'));import build_pe as bp
rec=next(x for x in json.loads((P/'r2/exchange-build.json').read_text())['records']if x['system']=='me')
source=Path(rec['output']);old=source.read_bytes();assert lab.sha(old)==rec['sha256'];h=int.from_bytes(old[60:64],'little');obj=lab.LEObject(old,h,0)
head=0xbbb8;resume=0xbbc1;orig=obj.read(head,9);assert orig==bytes.fromhex('f00fb10ab800000000')
entry=(obj.size+15)&~15;native=entry+128
nativecode=orig+lab.jump(native+len(orig),resume)
fallback=native+len(nativecode)
restore='push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd'
body='pushfd;cli;cmp eax,[edx];jne failure;lock btr dword ptr [edx],0;cmp eax,eax;jmp finished;failure:mov eax,[edx];finished:'+restore+';mov eax,0'
fb=lab.asm(body,fallback);fb+=lab.jump(fallback+len(fb),resume);guard=bp.guard(entry,native,fallback);assert len(guard)<=128
blob=guard.ljust(128,b'\x90')+nativecode+fb;blob=blob.ljust((len(blob)+15)&~15,b'\x90')
end=entry+len(blob);capacity=obj.npages*obj.pagesize;assert end<=capacity
slack=obj.read(entry,len(blob));assert all(v in [0,0xcc,0x90]for v in slack)
b=bytearray(old);obj.write(b,entry,blob);obj.write(b,head,lab.jump(head,entry).ljust(len(orig),b'\x90'));struct.pack_into('<I',b,obj.record,end)
out=O/'native/me/NTKERN.VXD';out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
# Every byte outside the exact gateway, old spare capacity and size field stays.
allowed={obj.offset(at)for at in range(entry,end)}|{obj.offset(at)for at in range(head,head+len(orig))}|set(range(obj.record,obj.record+4))
assert all(old[i]==b[i]or i in allowed for i in range(len(old)))
count=int.from_bytes(old[h+0x44:h+0x48],'little');unchanged=[]
for j in range(1,count):
 a=lab.LEObject(old,h,j);z=lab.LEObject(b,h,j);assert a.read(0,min(a.size,a.npages*a.pagesize))==z.read(0,min(z.size,z.npages*z.pagesize));unchanged.append(j+1)
report={'system':'me','file':'NTKERN.VXD','source':str(source),'baseline':str(source),'baseline_sha256':lab.sha(old),'source_sha256':lab.sha(old),'output':str(out),'output_sha256':lab.sha(bytes(b)),'object':1,'object_size_before':obj.size,'object_size_after':end,'existing_capacity':capacity,'no_new_pages_or_fixups':True,'other_objects_exact':unchanged,'sites':[{'kind':'conditional-BTR','head':head,'CAS':head,'entry_rva':head,'guard_rva':entry,'native_rva':native,'fallback_rva':fallback,'resume_rva':resume,'original_span':orig.hex(),'guard_hex':guard.hex(),'native_hex':nativecode.hex(),'fallback_hex':fb.hex(),'operation':'protected conditional LOCK BTR bit 0','body':body,'condition':'Compare the complete expected word first. On mismatch leave memory untouched; preserve the full-word comparison flags for the original boolean-return tail.'}]}
(O/'native-build.json').write_text(json.dumps([report],indent=2));print(json.dumps({'prepared':'conditional BTR','object_size':end,'capacity':capacity,'other_objects_exact':unchanged}),flush=True)

