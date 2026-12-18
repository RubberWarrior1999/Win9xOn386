"""Read-only validation of all original binding predicates with process PDE view."""
from pathlib import Path
import json,sys,datetime,importlib.util,socket
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path[:0]=[str(S/'source'),str(N/'source')]
from process_context_reader import ProcessContextReader,bind_parent_with_context
from system_profile_runtime import bind_kernel32,bind_vwin32
case=E/'windows/me-system-12';assert json.loads((case/'process.json').read_text())['pid']==15436
sp=importlib.util.spec_from_file_location('same_VM_readonly_context',P.parent/'86box-eisa-master-local/vmctl.py');vm=importlib.util.module_from_spec(sp);sp.loader.exec_module(vm)
c=vm.Client(case);c.sock.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
try:
 info=rpc('info');assert info['paused'] and info['held'] and info['hard_resets']==1
 class Backend:
  def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 reader=ProcessContextReader(Backend());meta=rpc('eapi metadata');records=[]
 for at in range(0,meta['records'],16):records+=rpc(f'eapi records {at} 16')['records']
 build=json.loads((N/'guest-system-r2/build.json').read_text());uid=bytes.fromhex(build['UID'])
 mail=json.loads((case/'mailbox-location.json').read_text())['physical'];data=reader.physical(mail,4096)
 parent=bind_parent_with_context(reader,records,uid,mail,data,build);cr3=parent['accepted']['CR3']
 kernel=bind_kernel32(reader,cr3,data);vwin=bind_vwin32(reader,cr3)
 journal,walk=reader.read(cr3,build['symbols']['_J'],32768);assert journal[16:32]==uid
 after=rpc('info');assert after['ms']==info['ms'] and after['hard_resets']==info['hard_resets']
 result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=True,guest_ms_unchanged=info['ms'],
  parent=parent,KERNEL32=kernel,VWIN32=vwin,journal_header=journal[:32].hex(),journal_walk=walk,
  no_VM_step_or_RAM_write_or_PTE_repair=True,original_identity_and_physical_mailbox_predicates_retained=True,
  remaining='This is a coherent read-only runtime observation, not a global page lifetime proof or optimization admission.')
 out=S/'Me12-native-context-binding-qualification.json';assert not out.exists();out.write_text(json.dumps(result,indent=2))
 print(json.dumps(dict(passed=True,parent_CR3=hex(cr3),private_PDE=hex(parent['private_PDE_context']['recorded_PDE']),
  kernel32_base=hex(kernel['image_base']),public_routes=[dict(name=x['name'],route=x.get('route_on_disk_pointer')) for x in kernel['functions']],
  VWIN32_workers=len(vwin['accepted']['workers']),journal_UID_valid=True,no_guest_step=True)))
finally:c.close()
