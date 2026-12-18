"""Read-only discovery of one live run-specific mailbox, independent of current CR3."""
import dataclasses,struct
MAGIC=b'W9XPR10\0';RUN=0x3c0;SEAL=0x3d0;HEART=0x3e0;SIZE=0x1000
KEY=struct.pack('<4I',0x9e3779b9,0xa5d6c3f1,0x13579bdf,0xc001d00d)
def seal(run_id):return bytes(a^b for a,b in zip(run_id,KEY))
@dataclasses.dataclass(frozen=True)
class Header:
    phase:int;done:int;cookie:int;heartbeat:int
def header(raw,run_id,phase=None):
    if len(run_id)!=16 or len(raw)<SIZE or raw[:8]!=MAGIC:return None
    version,p,command,done,errors,cookie=struct.unpack_from('<6I',raw,8)
    if version!=1 or not 1<=p<=16 or not cookie or raw[RUN:RUN+16]!=run_id or raw[SEAL:SEAL+16]!=seal(run_id):return None
    if phase is not None and (p!=phase or done!=phase-1):return None
    return Header(p,done,cookie,struct.unpack_from('<I',raw,HEART)[0])
class Locator:
    """backend.read_phys/step are read-only except advancing the private VM.

    Discovery never writes a challenge into untrusted RAM. The guest seals its
    per-run ID at runtime; passive file-cache copies have an all-zero seal.
    A heartbeat change rejects sealed residual copies from this same run.
    Ambiguous live candidates fail closed. CR3/current-process hints are not
    trusted: discovery is over raw RAM, with one physical mailbox selected.
    """
    def __init__(self,backend,run_id,low=0x100000,high=32*1024*1024):
        assert len(run_id)==16
        self.backend=backend;self.run_id=run_id;self.low=low;self.high=high;self.events=[]
    def candidates(self,phase=1):
        found={}
        for at in range(self.low,self.high,65536):
            block=self.backend.read_phys(at,min(65536,self.high-at));pos=block.find(MAGIC)
            while pos>=0:
                address=at+pos
                if address&4095==0 and address+SIZE<=self.high:
                    raw=block[pos:pos+SIZE]
                    if len(raw)<SIZE:raw=self.backend.read_phys(address,SIZE)
                    h=header(raw,self.run_id,phase)
                    if not h and raw[RUN:RUN+16]==self.run_id and raw[SEAL:SEAL+16]==seal(self.run_id):
                        p,command,done=struct.unpack_from('<3I',raw,12);self.events.append({'status':'signed_diagnostic_only_not_liveness_proof','address':address,'phase':p,'command':command,'done':done,'driver_stage':struct.unpack_from('<I',raw,332)[0],'last_error':struct.unpack_from('<I',raw,336)[0]})
                    if h:found[address]=h
                pos=block.find(MAGIC,pos+1)
        return found
    def locate(self,phase=1,advance_ms=500):
        before=self.candidates(phase)
        if not before:self.events.append({'status':'pending_no_signed_candidate','phase':phase});return None
        self.backend.step(advance_ms);live=[]
        for address,old in before.items():
            new=header(self.backend.read_phys(address,SIZE),self.run_id,phase)
            if new and new.cookie==old.cookie and new.heartbeat!=old.heartbeat:live.append(address)
        self.events.append({'status':'verified_one_live' if len(live)==1 else 'pending_no_live' if not live else 'pending_ambiguous_live','signed_candidates':len(before),'live_candidates':len(live),'phase':phase})
        return live[0] if len(live)==1 else None
    def valid(self,address,phase=None):return header(self.backend.read_phys(address,SIZE),self.run_id,phase)
