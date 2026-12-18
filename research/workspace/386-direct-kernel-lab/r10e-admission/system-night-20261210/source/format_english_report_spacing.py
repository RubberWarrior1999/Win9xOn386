"""Editorial spacing only; retain the prior publication and certify both."""
from pathlib import Path
import json,hashlib,datetime,re
N=Path(__file__).resolve().parents[1];p=N/'FINAL-REPORT-EN.md';s=p.read_text()
old=N/'report-drafts/published-report-EN-v1.md';assert not old.exists();old.write_bytes(p.read_bytes())
changes={
'on386':'on 386','on10December2026':'on 10 December 2026','at05:38:56UTC':'at 05:38:56 UTC',
'to18:08:56UTC':'to 18:08:56 UTC','to18:38:56UTC':'to 18:38:56 UTC',
'the09:08heartbeat':'the 09:08 heartbeat','and11:37recovery':'and 11:37 recovery',
'retains260variants:124localUNSAT,135SAT':'retains 260 variants: 124 local UNSAT, 135 SAT',
'including22priorities and11family':'including 22 priorities and 11 family',
'has101services':'has 101 services','workers59h':'workers 59h','the54entry normal DDB table':'the normal DDB table of 54 entries',
'passed1,728normal':'passed 1,728 normal','SSApaths':'SSA paths','IF=0and':'IF=0 and',
'original32B, exact32B and compact30B':'original 32 B, exact 32 B and compact 30 B',
'object1:1B18h(FE/SE) or1:1B20h(Me)':'object 1:1B18h (FE/SE) or 1:1B20h (Me)',
'has51local and51interferenceUNSAT':'has 51 local and 51 interference UNSAT',
'plus1,224paired':'plus 1,224 paired','restores26code-window':'restores 26 code window',
'checksum(28byte':'checksum (28 byte','remove4KB':'remove 4 KB',
'proofs,240prior API pairs,60new':'proofs, 240 prior API pairs, 60 new',
'ADD[ECX],0write':'ADD [ECX],0 write','matchesR4':'matches R4','are384abstract-writer pairs':'are 384 pairs with abstract writers',
'SixteenRO':'Sixteen RO','R1Unicorn':'R1 Unicorn','andR2restarts':'and R2 restarts','WindowsCOW':'Windows COW',
'covers732files':'covers 732 files','heap0flags20000080h':'heap0 flags 20000080h',
'Mask188h at1:62D0 and80000188h at1:62D4':'Mask 188h at 1:62D0 and 80000188h at 1:62D4',
'twoUNSAT/oneSAT':'two UNSAT/one SAT','Another48controls':'Another 48 controls',
'PageLock1:D288hbody with PageCommit':'PageLock 1:D288h body with PageCommit',
'FF800000haperture':'FF800000h aperture','E35Bhpressure':'E35Bh pressure','a0/1cut':'a 0/1 cut',
'end1/1':'end 1/1','ends2':'ends 2','covers45modules':'covers 45 modules',
'profiles,1,200samples and25functional':'profiles, 1,200 samples and 25 functional',
'approximately3model':'approximately 3 model','approximately9':'approximately 9',
'Intel386documents4+5cycles versus2+3':'Intel documents 4+5 cycles versus 2+3 for the 386',
'linked86Boxhandlers charge3+3for':'linked 86Box handlers charge 3+3 for','CPUmodel':'CPU model','FLAGSsnapshot02':'FLAGS snapshot 02',
'has3,072samples in four768sample cohorts':'has 3,072 samples in four cohorts of 768 samples',
'provisionalR2Am386 andR3Am386':'provisional R2 Am386 and R3 Am386',
'approximately2EQcycles onAm386':'approximately 2 EQ cycles on Am386','approximately1for':'approximately 1 for',
'AMDprofiles':'AMD profiles','samples,A/A,ABBA/BAAB,unrolls,MAD,IQR,paired':'samples, A/A, ABBA/BAAB, unrolls, MAD, IQR, paired',
'are86Boxmodel':'are 86Box model','exited0on':'exited 0 on','at18:04:03UTC':'at 18:04:03 UTC',
'processIDs':'process IDs','passed74function/54dataCOFF comparisons':'passed COFF comparisons of 74 functions and 54 data items',
'a258,342retirement native positive control':'a native positive control of 258,342 retirements',
'The16phase nongame Me12workload':'The 16 phase nongame Me12 workload','its9,000secondminimum':'its minimum of 9,000 seconds',
'after15:38:56UTC':'after 15:38:56 UTC','Windows95media':'Windows 95 media','installedSEdisk':'installed SE disk',
'x87and USER/GDIhot':'x87 and USER/GDI hot','Potential4KB/two-byte':'Potential 4 KB and two byte',
'ILPcoefficients':'ILP coefficients','passed63file':'passed 63 file','twoStrictstreams':'two Strict streams',
'RAWfiles':'RAW files','Me10delta/base':'Me10 delta/base','Me10RAWwas':'Me10 RAW was','SSDfree':'SSD free',
'sampledminimum':'sampled minimum','R10eallocation':'R10e allocation','sessionnetgrowth':'session net growth',
'decimalGB,sampled':'decimal GB, sampled','sharedSSD':'shared SSD','Largestnewfiles':'Largest new files',
'gates:REPRODUCTION-AND-GATES-ES.md':'gates: REPRODUCTION-AND-GATES-ES.md',
'checkpoint:checkpoints':'checkpoint: checkpoints','ACTIVE-SYSTEM-NIGHTpointer':'ACTIVE-SYSTEM-NIGHT.json pointer',
}
for a,b in changes.items():s=s.replace(a,b)
s=re.sub(r'(?<=\d)GB\b',' GB',s)
s=s.replace('Reproduction and gates: REPRODUCTION-AND-GATES-ES.md.','Reproduction and gates: `REPRODUCTION-AND-GATES-ES.md`.')
p.write_text(s,encoding='utf-8')
out=N/'final-report-editorial-publication-r2.json';assert not out.exists()
out.write_text(json.dumps(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 previous_EN_SHA256=hashlib.sha256(old.read_bytes()).hexdigest(),current_EN_SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),
 current_ES_SHA256=hashlib.sha256((N/'FINAL-REPORT-ES.md').read_bytes()).hexdigest(),
 only_editorial_spacing_changed=True,previous_version_preserved=str(old.relative_to(N))),indent=2))
print('English spacing revised; prior publication and hashes preserved')
