# Windows 98 FE, 98 SE and Me: 386 ISA revision R5

December 2, 2026. R5 adds **63 VGA.DRV simplifications per OS (189 total)** and **four additional 386-compatible Me RT.SYS CAS paths**, preserving R4. Four binaries change: three runtime VGA.DRV files and one RT.SYS. All three ISOs were built and file-verified.

## VGA.DRV

Both runtime and MINI variants were reviewed in each OS. No executable CMPXCHG/XADD/BSWAP requiring an additional fallback was established in these VGA files. The 27 NE CAS byte hits fall inside other instructions in the identified decode.

The accepted optimization is **SHL register,1 → ADD register,register**, restricted to registers. Results and defined CF/OF/SF/ZF/PF agree. SHL leaves AF undefined; ADD defines it. Every accepted site therefore has a CFG proof that a defined AF overwrite precedes any observation. Calls, returns, flag saves, BCD adjustments and unresolved flow stop the proof.

Each decoded runtime file has 74 candidates; 63 pass. Instruction sizes and all offsets, exports, fixups and file lengths are unchanged. No VGA memory/port access is replaced. MINI remains unchanged; distinct files sharing the name are not substituted for each other.

Intel's 80386 nominal timing is 3 clocks for a register shift by one and 2 for register ADD. This is one nominal cycle per executed replacement, **not a measured graphics speedup percentage**. It applies when this VGA.DRV is used, not to another card's accelerated driver.

There were **136,302 operand comparisons**, covering every 8-bit value, every AX value and boundary/random inputs for other word registers. Upper 32-bit register portions and all defined flags were compared; all flags agree after a defined AF overwrite. Another **1,024 comparisons** execute two original four-doubling carry chains through SBB. A LAHF negative control demonstrates why AF use must be checked. See [the VGA report](vga-review/README-EN.md).

These are portable arithmetic substitutions, not changes to BSWAP/XADD/CMPXCHG CPU selectors. No complete Windows graphics session, visual test or performance benchmark was run.

## Me RT.SYS CMPXCHG paths

| Original CAS RVA | Case | 386 alternative |
| --- | --- | --- |
| 0x1034 | publication | conditional protected XCHG |
| 0x1232 | coalescing-increment | conditional protected LOCK INC |
| 0x1e96 | drain | conditional protected XCHG |
| 0x279e | conditional-API | protected CMP/JNE/XCHG conditional fallback |

These cover the four CMPXCHG sites identified in the examined RT original. A 486 or newer retains original native code; no-CPUID 486 detection remains intact.

Whole-loop shortcuts run **only when incoming IF is already clear**. With IF set, the original loads, branches and ordering are cloned and only each atomic compare/update is protected. A changing desired-node global is therefore not assumed stable across an interrupt. The conditional API always retains its complete comparison.

Publication preserves initialization of the node link before publishing and the original already-published result case. The counter does not increment again if another access already reached its desired successor. The drain retains the old ESI/expected snapshot when another consumer cleared the head. RtCompareExchange preserves the output value and boolean result.

There were **70,400 original-binary comparisons**: whole counter/API functions through RET, and publication/drain continuations or early exit before node processing. GPRs, EFLAGS, head, both node links, output, live stack and locals were compared. Coverage includes four CPU profiles, both IF states, two load bases, output aliasing, head changes, 192 desired-node changes and 64 clears after a failed CAS.

Another **480 comparisons** independently supply expected/current heads with IF=0, testing all shortcut branches through their continuations. These include artificial fragment-entry states and are not presented as all being naturally reachable from the full function. RT's total is **70,880 comparisons**.

Incoming IF is restored, including IF=0, with no unconditional STI. No user-mode CLI was added. Protected paths assume one CPU, ordinary non-faulting RAM and no transient stack-scratch alias. SMP, NMI, DMA, MMIO and page-fault safety are not established. Other RT hardware instructions/checks, including WRMSR paths, remain; covering four CAS sites is not a complete 386 real-time-driver port.

## Counts, rejected cases and preservation

instruction-counts.json separates 189 SHL replacements from four RT CAS sites served. Original instructions remain on compatible-CPU paths; this is not a claim that every CMPXCHG opcode was deleted.

The suggested Me NTKERN BTR case already has a protected CMP/JNE/MOV fallback. Unconditional BTR is wrong; conditional BTR would retain the comparison/IRQ/flag work while adding cost over the existing MOV. It was not adopted. CMPXCHG8B cases retain 64-bit comparisons and were not narrowed. remaining-decisions.json records these findings.

RT byte changes are restricted to intended gateways and required PE header fields, with code/relocations appended. VGA changes only the recorded instructions; headers, tables and every other byte are identical. binary-preservation.json provides hashes and checks.

## Media and reproduction

Five cabinets were rebuilt. Microsoft FDI checked **410 members**, including unchanged files: 112 FE, 98 SE and 200 Me. Runtime VGA is selected by source cabinet plus hash, preventing accidental replacement of MINI. Cache reuse also checks that the complete current replacement set is present.

Each ISO starts from its complete R4 image. All prior ISO9660 and Joliet files were compared: 5,134 FE, 3,542 SE and 956 Me per namespace. Only intended cabinets and notes differ. The interactive El Torito image is byte-exact, with no identity or key inserted. R4 ISOs are unchanged; no guest disk was modified.

Final Downloads images are Windows 98 FE - 386 ISA R5.iso, Windows 98 SE - 386 ISA R5.iso and Windows Me - 386 ISA R5.iso. ISO-build.json and adjacent SHA256 files identify them. The source/documentation package contains both languages, changed binaries and the unmodified prior R4 package. Another full copy of extracted originals is not included.

Reproduction requires the existing lab, originals and earlier inventories. Main order: vga-flow/build/tests; r5-build/tests/frozen-tests; media-prepare/build_cabinets/isos; finalize. source/ contains scripts/dependencies; iteration-log.json distinguishes build attempts, comparison passes and preliminary images. Per-site JSON records bytes, decisions and AF proofs.

**Not every possible path has been exhausted.** Generated code, overlapping entries, every indirect call and complete Windows/hardware behavior are not certified. There were no R5 guest boots, fresh installations or full graphics workloads in 86Box.

Primary timing/semantics reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), ADD and SAL/SHL entries. [Intel SDM](https://cdrdv2-public.intel.com/782156/325383-sdm-vol-2abcd.pdf) distinguishes post-486 CMPXCHG8B support. Specific sites/outcomes come from hash-identified local files.
