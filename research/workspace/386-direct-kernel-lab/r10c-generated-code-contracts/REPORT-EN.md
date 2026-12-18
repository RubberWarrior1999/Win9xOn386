# R10c: generated-code contracts and reverse-direction recipes

This continuation preserves R6e ISOs, compressed strict references, disks retained after cleanup, and earlier binary revisions. One installed FE copy was created for the new hidden observer. New transformations remain hypotheses/prototypes; none was applied to Windows code or ISOs.

## Repeat result

All eight phases completed with zero API errors. The signed 49-pair BitBlt/StretchBlt report matches the prior corrected comparison byte-for-byte, excluding only the run ID. Capture contains 417 complete blocks and 116 distinct code forms. Their multiset of instructions, bytes and internal targets matches the earlier run; no observed start fell outside its CFG and no fetch window changed. The targeted audit observed no BSWAP/XADD/CMPXCHG/CMPXCHG8B/INVLPG/CPUID in Am386 execution. This is not an all-ISA certificate.

This Windows run is FE on Am386 DX-40, 32 MiB, Cirrus GD5422 ISA, 640×480×8. SE and Me receive only the stated structural checks; there are no fabricated Windows profiles for them. Overall Windows elapsed times are not treated as a speedup: the observer adds host cost and scheduling can vary.

[Runtime analysis](runtime-buffer-contract-analysis.json), [complete-code qualification](generated-code-repeat-qualification.json).

## Who reads the buffer, and when

Consumers are `CIRRUS.DRV` segment 3 at `3065h` (`F3 67 A5`, REP MOVSW) and `306Ah` (`F3 67 A4`, REP MOVSB): USE16 code with 32-bit addresses. Loaded windows match the complete installed file, SHA-256 `0e1db781c56d10477618922c95c03c29a8bc7d5e9b0d474d715e3a67530504b6`. Source is DIBENG object 19’s data alias; destination mappings use video-aperture physical pages A1000h–A4000h. Proofs do not treat VRAM as ordinary RAM.

All 4,635 reads are preceded by 209 completed clears in DIBENG segment 4 at `09ABh`: `F3 66 AB`, REP STOSD using **16-bit DI/CX**, EAX=0 and DF=0. Every copied range is covered by a clear after generation and before copying. Checks include completion, nonwrapping bounds and preservation of upper EDI/ECX halves.

Z3 proves that every read byte belongs to a clearing iteration and that its value at this boundary is independent of both the old and compacted code image. This resolves these code-as-data coincidences in the observed workload. The 50 earlier matches intersecting instructions were single `00` bytes; they did not demonstrate semantic reads of active code.

Capture recorded 122 first changes of a 64-byte window, with no record overflow. They include ordinary generator rewrites and buffer clears; not every change starts a data epoch. Raw `previous_opcode_completed` means the callback saw no abort; a REP chunk alone does not establish full completion. Clear certification uses complete REP records instead.

This does not authorize persistent helpers in recovered bytes: the object remains mutable and is overwritten. It also does not close unexecuted callers, every physical alias, or arbitrary intermediate dataflow. ACPI/1394BUS’s 609 bytes remain separate, with no new global recertification or reuse.

[Qualified owner](copy-consumer-owners.json), [temporal/page evidence](copy-lifetime-page-provenance.json), [Z3 reset proof](zero-fill-code-observer-proof.json).

## Actual exceptions

This run’s 25,810 aborted opcode callbacks exactly match 25,810 generated-code #PFs. All 25,810 matching-site reentries complete their opcode, with no aborted reentries or pending record replacements. There are 50 buckets; all 50 retained context pairs preserve eight GPRs and CR3. These are per-bucket samples, not complete register capture for every fault.

| #PF error | Events |
|---|---:|
| 4 | 12820 |
| 5 | 12821 |
| 6 | 112 |
| 7 | 57 |

Errors include absent pages and user-mode read/write protection. JSON retains before/after PTEs and instructions. Matching reentries are not universally assumed to be the first handler return; counters and preserved pairs support the observed recovery. A protection fault is not automatically labeled COW, and the entire handler has not been identified.

VFLATD’s banked-video design is compatible with observed mapping changes. Microsoft documents that an access spanning two mutually exclusive banks can fault repeatedly; byte reads are therefore not fused into an unaligned DWORD merely because their RAM values match. [Microsoft source](https://devblogs.microsoft.com/oldnewthing/20040827-00/?p=38033).

The earlier run contained 25,806 aborts and filtered most #PFs. Those historical results are not rewritten: this run has four extra faults, the same 1,798,228 completed opcodes, and the same generated-code multiset.

## Reverse traversal and new hypothesis

Search now includes MOV+SUB with DF=1, retaining full-state and operand-fault checks. All 157 prior prototypes still have DF=0 and no synchronous DF changes or opaque calls in their CFG. Direct reverse-direction substitutions yield no additional approved prototypes.

Forty stores in twenty DF=1 blocks use `ES:[EDI-3]` followed by `SUB EDI,4`. STOSD uses `ES:[EDI]`, requiring pointer adjustment and a full-block proof. Four byte loads can be value-equivalent to one DWORD; widening is nevertheless rejected because access width, order and bank-boundary behavior differ.

Exact-size hypothesis, in a context where the final ADD establishes flags:

```asm
; original: 10 bytes
MOV ES:[EDI-3],EAX   ; 26 89 47 FD
SUB EDI,4            ; 83 EF 04
ADD ESI,8            ; 83 C6 08

; alternative: 10 bytes, DF=1
LEA EDI,[EDI-3]      ; 8D 7F FD
STOSD                ; AB
LEA EDI,[EDI+3]      ; 8D 7F 03
ADD ESI,8            ; 83 C6 08
```

Z3 reports UNSAT for normal-exit difference and SAT for strict fault-context equality: EDI is biased by -3 at the store. Effective address, segment and operand width match. Another proof establishes restart under the explicit assumption that the handler preserves state and is transparent to transient EDI/opcode form. Windows samples do not prove that property on all paths. Approval remains withheld; code observers and instruction-fetch faults also remain.

The forty sites are pointer-bias hypotheses, not forty ready applications of this exact sequence: the required closing ADD has not been established at all sites. No per-operation CLD/STD or CPU selector is added. The native 486 route remains intact.

[Directional catalogue](directional-superopt/directional-analysis.json), [reverse sites](reverse-direction-candidates.json), [exact10 proof](biased-store-exact10-proof.json), [conditional restart relation](biased-restart-relational-proof.json).

## Independent CPU measurements

Approximate cycles saved in the 86Box model; positive favors the alternative. Sixteen alternating AB/BA samples of 1,000 calls per sequence, USE32, DF=1. Flag-changing isolated examples measure cost without functional substitution approval. The ten-byte variant starts EDI=82003h so both stores target aligned 82000h. Initial thirteen-byte measurements included a common LEA; the ten-byte repeat removes that preparation from the body and confirms the difference.

| CPU profile | Reverse LODS32 | Reverse STOS | Exact10 biased store |
|---|---:|---:|---:|
| 386 (40.00 MHz) | 1.01 | 5.97 | 1.99 |
| dx2 (66.67 MHz) | -2.96 | 1.96 | 0.00 |
| dx4 (100.00 MHz) | -3.02 | 1.93 | 0.00 |
| am5x86 (133.33 MHz) | -3.02 | 2.01 | 0.00 |
| am5x86_160 (160.00 MHz) | -3.08 | 2.01 | 0.00 |

The exact-size candidate changes from 2236 to 2176.5 median PIT ticks per sample on Am386: about two cycles per call. It has no measured savings on the 486 profiles. Documented predecoded 386 base cost is 6 versus 10 cycles for these bodies, excluding fetching, prefixes and the memory system; the interpreter result is not presented as a manual or physical-hardware result. No new Windows speedup is measured.

[PIT results](measurements-summary.json); [Intel MOVS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOVS.htm), [Intel exception/restart rules](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s09_08.htm).

## DIBENG constructor and space

For FE, SE and Me, reconstructed private DIBENG preserves all original payloads, fixup tables and entry table. It retains vetoed expansion/loading metadata. Compared with selecting the complete stock file, it retains a 1,580-byte segment-5 tail, 58,784 extra fastload bytes and 251,072 extra file bytes. These are structural sizes relative to the reconstructed private copy, not measured resident-memory or compressed-ISO savings.

Three constructor candidates now select the original file byte-for-byte, preserving its 386 and native BSWAP paths. The FE candidate matches this run’s module and earlier controls. SE/Me have structural validation only. This does not certify arbitrary indirect callers or enlarged-limit queries as irrelevant; the tail is not reused and no ISO is promoted.

[Payload/fixup comparison](retired-DIBENG-helper-expansion.json), [constructor candidates](constructor-candidates.json).

## Reproduction, instrumentation and limits

The first restricted-environment launch did not create its automation server. Its private disk retained the initial SHA-256. Evidence was saved and a new ID prepared; the launch outside that isolation completed. This is invalid instrumentation, not a Windows failure; no more specific startup cause is asserted without evidence.

Generators and ROM scripts in `source/` produce captures/measurements. `prepare_contract_trial.py` clones retained FE, changes the benchmark ID, clears its output and copies CFG/NVR. `build_contract_observer.py` rebuilds only private automation with the same CPU/exception objects. `contract_controls.py original-am386` runs eight hidden phases. Reproduce checks with analyzers, `prove_zeroed_buffer_epochs.py`, `check_prototype_preconditions.py`, `prove_biased_store.py`, `prove_biased_restart_relation.py` and `qualify_new_generated_code.py`. Timing commands are `directional_recipe_timing.py CPU` and `bare_biased_store_timing.py CPU`, where CPU is `386`, `dx2`, `dx4`, `am5x86` or `am5x86_160`.

Scripts reject reuse of trials; repeat in another private root and adapt constant O in script copies. They require the preserved workspace, Python, Z3/Capstone dependencies and existing compiler/86Box; the documentation ZIP contains no Windows installations, emulators or disks. ROM tests have no Windows HDD. The 114 removed images were not recreated: only one new installed copy and small benchmark floppies were created.

Historical preservation includes 14 checks but repeats the executable once: thirteen unique historical contents. Current verification deduplicates them and also checks retained media, verifying compressed strict contents in memory. This current report supersedes assumptions that removed historical paths still exist.

Remaining gates: all indirect/unexecuted callers; complete handler contract for related states; instruction-fetch and COW behavior of the optimized variant; generation overhead; application/installation/stability tests across all three systems. The 486 profiles retain originals when no improvement exists.

[Preserved references](reference-preservation.json), [cleanup and exact recovery](../cleanup-20261204/README-EN.md), [prior family](../r10b-sign-hybrid-audit/SUPEROPT-EN.md).
