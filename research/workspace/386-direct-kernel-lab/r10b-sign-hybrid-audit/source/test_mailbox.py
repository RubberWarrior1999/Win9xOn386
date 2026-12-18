from pathlib import Path
import json,struct
from mailbox import *
O=Path(__file__).resolve().parent.parent
RUN_A=bytes.fromhex('00112233445566778899aabbccddeeff');RUN_OLD=bytes.fromhex('112233445566778899aabbccddeeff00')
def data(run_id=RUN_A,live_seal=True,beat=4,phase=1):
    b=bytearray(SIZE);b[:8]=MAGIC;struct.pack_into('<6I',b,8,1,phase,0,phase-1,0,0x12345678);b[RUN:RUN+16]=run_id
    if live_seal:b[SEAL:SEAL+16]=seal(run_id)
    struct.pack_into('<I',b,HEART,beat);return b
class Backend:
    def __init__(self,pages,active,cr3s=(0x1000,0x2000)):
        self.ram=bytearray(0x600000);self.active=list(active);self.cr3s=list(cr3s);self.cr3=cr3s[0];self.process='benchmark';self.writes=0
        for at,b in pages.items():self.ram[at:at+SIZE]=b
    def read_phys(self,a,n):return bytes(self.ram[a:a+n])
    def step(self,ms):
        self.cr3=self.cr3s[-1];self.process='different_process'
        for a in self.active:
            v=struct.unpack_from('<I',self.ram,a+HEART)[0];struct.pack_into('<I',self.ram,a+HEART,(v+1)&0xffffffff)
    def write_phase(self,*args):self.writes+=1;raise AssertionError('Discovery must never write')
checks=[]
def test(name,pages,active,expected,run_id=RUN_A,phase=1):
    b=Backend(pages,active);l=Locator(b,run_id,high=len(b.ram));actual=l.locate(phase);assert actual==expected,(name,actual,expected);assert b.writes==0;checks.append({'case':name,'passed':True,'result':actual,'events':l.events,'CR3_after':b.cr3,'active_process_after':b.process})
test('CR3_switch_and_other_current_process',{0x110000:data()},[0x110000],0x110000)
test('old_run_residual_rejected',{0x110000:data(RUN_OLD),0x220000:data()},[0x220000],0x220000)
test('same_run_frozen_residual_rejected',{0x110000:data(),0x220000:data()},[0x220000],0x220000)
test('passive_file_image_with_correct_ID_has_no_runtime_seal',{0x110000:data(live_seal=False)},[0x110000],None)
test('all_candidates_stale_is_pending_not_OS_failure',{0x110000:data()},[],None)
test('two_live_mailboxes_fail_closed',{0x110000:data(),0x220000:data()},[0x110000,0x220000],None)
test('wrong_run_ID_never_accepted',{0x110000:data()},[0x110000],None,run_id=RUN_OLD)
test('wrong_phase_never_written',{0x110000:data(phase=2)},[0x110000],None)
test('heartbeat_wrap_is_live',{0x110000:data(beat=0xffffffff)},[0x110000],0x110000)
test('unmapped_virtual_current_process_does_not_hide_live_physical_page',{0x330000:data()},[0x330000],0x330000)
class Reuse(Backend):
    def step(self,ms):self.ram[0x110000:0x110000+SIZE]=data(RUN_OLD)
b=Reuse({0x110000:data()},[]);l=Locator(b,RUN_A,high=len(b.ram));assert l.locate() is None;checks.append({'case':'physical_frame_reused_during_liveness_probe','passed':True})
ids={RUN_A,RUN_OLD};assert len(ids)==2 and seal(RUN_A)!=seal(RUN_OLD)
(O/'mailbox-regressions.json').write_text(json.dumps({'passed':True,'tests':checks,'discovery_RAM_writes':0,'timeouts_are_OS_failures':False,'scope':'Pure deterministic backend regressions, independent from any Windows run. Real-VM validation still required.'},indent=2),encoding='utf-8');print('Mailbox regressions passed:',len(checks),'cases; zero discovery writes',flush=True)
