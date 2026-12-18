"""Stop after actual descriptor publication; do not stub the real warmup path."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_vmm_heap0_flags.py').read_text()
changes={
"u.emu_start(bases[21]+0x16509,bases[21]+0x16532,count=1000)":"u.emu_start(bases[21]+0x16509,bases[18]+0x193b,count=1000)",
"u.reg_read(UC_X86_REG_ESP)==esp":"u.reg_read(UC_X86_REG_ESP)==esp-0x5c",
"'ESP_restored':True":"'stopped_before_real_warmup':True,'ESP_matches_pending_frame':True",
"'caller':[21,'0x16509..0x16532']":"'caller':[21,'0x16509..0x16532'],'init_fixture_stop':[18,'0x193b before real warmup']",
"'No native init reachability/live descriptor or installed VMM byte identity yet'":"'No native init reachability/live descriptor or installed VMM byte identity yet; fixture stops before actual warmup, not a completed initializer'"
}
for a,b in changes.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
exec(compile(s,'heap0-provenance-before-real-warmup','exec'),{'__file__':str(__file__),'__name__':'heap0_r3'})
