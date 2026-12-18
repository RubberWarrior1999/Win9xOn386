"""Reuse the private PIT harness, with a distinct output directory."""
import lea67_timing as B
import sys
B.O=B.P/'r8-prefix-movzx/lea-mov/timing-reviewed';B.O.mkdir(parents=True,exist_ok=True)
B.PAIRS=[('absolute-C7-same-six-bytes','8d0578563412','c7c078563412',0x12345678),('absolute-B8-shorter-five-bytes','8d0578563412','b878563412',0x12345678),('base-register','8d03','8bc3',0x1234ffff),('16bit-offset-zero-extension','678d07','0fb7c3',0xffff)]
B.CUSTOM_SCOPE='LEA versus MOV/MOVZX protected USE32 calibration; identical call/RET/input/loop overhead, IRQs masked, paging disabled. C7 and register pairs keep lengths; compact B8 is a timing-only shorter control, not strict-layout approval. Source upper halves nonzero. PIT measures the 86Box interpreter, not physical CPU or Windows workload.'
B.CUSTOM_COSTS={name:{'old':2,'new':3 if 'zero-extension'in name else 2,'instructions':['LEA','MOVZX'if 'zero-extension'in name else'MOV'],'scope':'Intel 80386 bare execution entries; prefix/fetch/decode/SIB totals are measured separately.'}for name,*_ in B.PAIRS}
B.run(sys.argv[1])
