"""Complete sequences with common call/loop overhead; independent CPU profiles."""
import lea67_timing as B
import sys,json
B.O=B.P/'r8-prefix-movzx/lea-sequences/timing';B.O.mkdir(parents=True,exist_ok=True)
seeds=json.loads((B.O.parent/'seed-proofs.json').read_text())['cases'];ebx=0x1234ffff;esi=0x87650001
expected=[(ebx+esi*2+12)&0xffffffff,(ebx+esi*4)&0xffffffff,(ebx*6)&0xffffffff,0x89ab007f]
B.PAIRS=[(s['name'],''.join(s['original']),''.join(s['alternative']),v)for s,v in zip(seeds,expected)]
B.CUSTOM_SCOPE='Complete sequence calibration. Same register inputs and common call/RET/loop overhead, IRQs masked, paging disabled. Fused sequences are endpoint experiments and do not pass strict TF layout. SHL→ADD has an undefined-AF gate. Two exact-size prefix removals keep both boundaries. PIT measures the pinned 86Box interpreter; no Windows or physical-hardware speedup is claimed.'
B.CUSTOM_COSTS={s['name']:{'old':old,'new':new,'scope':'Intel 80386 instruction execution entries summed; prefixes, fetch/decode, SIB and dependency totals are separately measured.'}for s,old,new in zip(seeds,[4,4,5,4],[2,2,4,4])}
B.run(sys.argv[1])
