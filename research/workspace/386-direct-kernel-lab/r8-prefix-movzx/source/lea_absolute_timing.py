"""Exact five-byte candidates from Cirrus and NVIDIA; common result wrappers."""
import lea67_timing as B
import sys
B.O=B.P/'r8-prefix-movzx/lea-mov/absolute67-timing';B.O.mkdir(parents=True,exist_ok=True)
B.PAIRS=[('CIRRUSLG-EBX-116C','678d1e6c118bc3','bb6c1100008bc3',0x116c),('NVDISP-EDX-18','678d1618008bc2','ba180000008bc2',0x18),('NVDISP-EBX-40','678d1e40008bc3','bb400000008bc3',0x40),('NVDISP-EBX-6B','678d1e6b008bc3','bb6b0000008bc3',0x6b)]
B.CUSTOM_SCOPE='Actual candidate bytes with a common MOV EAX,result wrapper for the harness checksum. Both candidate instructions occupy five bytes and perform no operand memory access. Code-entry/relocation approval remains independent. PIT measures the pinned 86Box interpreter, not physical CPU or Windows throughput.'
B.CUSTOM_COSTS={name:{'old':2,'new':2,'common_wrapper':2,'scope':'Intel 80386 bare instruction entries; old address prefix/fetch/decode are measured separately.'}for name,*_ in B.PAIRS}
B.run(sys.argv[1])
