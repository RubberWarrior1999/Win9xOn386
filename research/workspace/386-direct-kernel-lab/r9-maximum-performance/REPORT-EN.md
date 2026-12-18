# Windows 9x maximum performance research R9



This revision implements a separate experimental superoptimization toolchain for Windows 98 FE, Windows 98 SE and Windows Me. The earlier ISO images, installed disks and strict research revisions remain unchanged. **No new optimization from R9 has been integrated into a Windows binary or ISO. The experimental line is not promoted.**



## Acceptance policy



The maximum performance line may change instruction counts, sizes, internal addresses and old TF/#DB event sequences. Debuggers must still work on the modified code. The strict line remains available as a reference.



Functional behavior, live registers and flags, stack ABI, atomicity, concurrency, memory order, permissions, COW, exception recovery and ring isolation remain mandatory. A proof at the end of a register-only window is insufficient to certify every instruction-fetch fault, handler, unwind record or incoming edge. Unknown preconditions and solver timeouts never authorize integration.



The policy is recorded in `policy-with-160.json`; `acceptance-tests.json` contains 14 acceptance regressions. Profiles remain separate for Am386 DX-40, Intel 486DX2-66, Intel DX4-100 and AMD Am5x86 at 133 and independently verified 160 MHz. The original path for higher CPUs remains the reference; this research does not insert per-operation CPU selectors.



## General synthesis implemented



`source/full_ssa.py` models 8/16/32-bit partial registers in complete 32-bit parents and complete 16/32/64-bit products for one-operand MUL/IMUL. It models MOV, MOVZX, MOVSX, LEA, arithmetic, comparisons, logical operations, shifts, rotations and SHLD/SHRD, with conservative undefined data and flag variables. A low-half result is never substituted for a live double-width product. ESP remains fully observable even when other observations are masked.



Operand memory accesses, segment/control/debug-register changes and uncertified LOCK/REP/repeated-size prefixes are barriers. Removing such an operation is not modelled as a no-op. This pass searches register computations; it is not a memory or atomic-operation superoptimizer.



`source/beam_superopt.py` implements bounded instruction-grammar enumeration, beam search and dynamic state deduplication. Sample vectors prioritize candidates but never prove them. It combines SIB scales, native arithmetic and logical encodings, signed binary addition/subtraction chains, affine decomposition, propagated constants and unchanged prefixes/suffixes. Shift-derived masks are generated from the actual operand width and count. A data-only Pareto screen cannot discard candidates that retain a required flag-producing suffix.



The accumulator grammar is deliberately bounded: it does not enumerate every possible x86 program or arbitrary multi-output register allocation. Prefix/suffix preservation and continuation liveness expose some multiple-register cases; unsupported or budget-limited cases remain retained. No claim of exhaustive superoptimization is made.



Windows of 3–5 instructions are investigated first, followed conditionally by 6–8, 9–16 and manageable complete basic blocks up to 24 instructions. Per-window, proof and module budgets are in `superopt/budgets.json`. Small searches use a beam of 32 and at most 25,000 expansions; module search budgets are 45 seconds. Larger searches require an earlier local equivalence and static evidence of potential benefit. These bounds explain coverage; budget exhaustion is not a safety result.



Z3 checks satisfiable preconditions first, then searches for a counterexample to full or explicitly live-masked state equality. Only UNSAT is a local proof. The normalized SMT cache includes preconditions and observations; fresh undefined symbols and generated let names are alpha-normalized without merging independent variables. Permanent counterexamples, initial flags and undefined choices are saved and replayed. SAT/UNKNOWN remain rejections or unresolved results. A 262,144-byte SMT limit prevents pathological queries from becoming approvals.



Continuation liveness distinguishes full and partial overwrites, flag reads, preserved CF across INC/DEC and undefined AF from logical operations. Every relaxation stores the following instruction witness. Correct fetch residency or exception recovery through that witness remains an independent integration requirement.



## Real module coverage and actual findings



The representative main-media corpus contains 13 distinct module hashes across VGA.DRV, DIBENG.DLL, GDI32.DLL, GDI.EXE and MSVCRT.DLL in FE, SE and Me. Discovery examined supported register windows in those modules; the bounded search selected **39 small windows, 9 medium windows and 1 large windows**. 8 larger stages were withheld for lack of a smaller proof; 0 stage records report module budget exhaustion. This is not a scan of every driver and component under the new general grammar.



The recorded searches returned **233 UNSAT results, 234 SAT results and 1 UNKNOWN**. Duplicate cost-guided searches reduce to **260 distinct alternatives, including 124 with a local UNSAT proof**. These include redundant or larger equivalent programs, not accepted optimizations. Two alternatives, in the two DIBENG module hashes, reduce size with a tied estimated execution sum. Small differences of a few thousandths of a cycle are rejected as ranking noise. **There are zero approved Windows integrations and no measured Windows speedup.**

The concrete DIBENG candidate appears at segment 3 offset 0x2194 in the FE/SE hash and in the Me hash. Original USE16 instructions: MOV ESI,EAX; AND ESI,0xE0000000; CMP ESI,0xC0000000. Alternative: MOV ESI,0xE0000000; AND ESI,EAX; the same CMP. The byte sequences are `668bf0 6681e6000000e0 6681fe000000c0` and `66be000000e0 6621c6 6681fe000000c0`, respectively: **17 → 16 bytes**. Full-state Z3 and 256 independent native-USE16 machine comparisons pass. The CMP makes the final flags equivalent; intermediate ESI and instruction boundaries change.

The actual bytes were measured in a protected USE16 code segment with D=0, base 0x10000 and a common far-call/operand-size32 RETF harness. The candidate itself gains no new calls, padding or selectors. The Am386 fixture improves from median 3,937 to 3,877 PIT ticks per 1,000 calls, approximately **2.011 model cycles per call**. DX2, DX4 and both Am5x86 profiles tie, so their original paths remain preferred for performance. Documented 80386 MOV+AND+CMP execution sums tie at six clocks; this model gain arises outside that bare execution sum. Windows indirect/shared entries, relocations, instruction-fetch exception recovery and installed-system performance remain pending. **The proposed byte is not yet reclaimed from a Windows module.**



No execution-frequency trace was obtained inside Windows. The priority score is explicitly static, not a CPU profile. The per-CPU front therefore contains estimates and null measurements, not a definitive production choice. USE16 formal analysis does not become a USE16 timing measurement merely because similar bytes execute in a USE32 fixture.



`catalog/source-evidence-index.json` records actual strong per-module locations for legacy shapes in these priority modules. The first global shape example is not assumed to be confirmed code. Even a strong entry/direct-flow boundary does not prove complete indirect-entry closure. Windows NT modules such as WIN32K and NTDLL are not silently treated as Windows 9x targets.



The legacy catalogue was reconsidered without changing old evidence: 8,852 defined-flag endpoint proposals comprise 6,080 with the old debug veto removed, 1,037 awaiting undefined-flag liveness and 1,735 strict local reference candidates. They still require current full-state modelling and code/entry/fault certification. All **628 BSWAP intermediate operand-fault counterexamples** and the two withdrawn GLU flag-at-memory-fault cases remain rejected. Atomic XADD/CMPXCHG constraints are unchanged.



## Automatically synthesized controls and measured cost



Six generated fixtures exercise the search independently of literal Windows byte patterns. They are **test programs, not discovered Windows sites**. All six have at least one UNSAT alternative. The selected pairs passed 768 independent Unicorn full-GPR/arithmetic-flag comparisons on unconstrained randomized inputs. The broader SSA machine suite passed 1,792 states and 22,497 defined observations. Undefined flags are not silently asserted equal.



The table reports approximate **pinned 86Box interpreter cycles saved per complete call**, derived from PIT deltas. Positive means faster. Each variant has 16 samples of 1,000 calls in alternating AB/BA order, with identical input, call/RET and loop overhead. Interrupts are masked and paging disabled for timing. Every emulator window was hidden. The emulator executable is pinned to SHA256 `fe68700e270ef79b6618a9b74864220e03fdc38512c76dc6aa1be2f216d55516`.



| Sequence | Bytes before → after including common wrapper | Am386 40 | DX2 66 | DX4 100 | Am5x86 133 | Am5x86 160 |
|---|---:|---:|---:|---:|---:|---:|
| multiply-7-and-add | 8 → 8 | 18.036 | 18.997 | 19.025 | 18.997 | 19.042 |
| XOR-cancellation | 15 → 5 | 3.989 | 2.011 | 1.928 | 2.011 | 2.011 |
| partial-register-zero-extension | 6 → 3 | 3.989 | 3.017 | 3.017 | 3.017 | 3.084 |
| word-shift-mask | 15 → 11 | 6.018 | 7.040 | 7.040 | 7.040 | 6.973 |
| three-LEA-affine | 10 → 4 | 3.989 | 2.011 | 1.928 | 2.011 | 1.877 |
| signed-binary-multiple-input | 18 → 19 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |




The multiply-7 fixture retains the final CMP, which makes all arithmetic flags equivalent; dropping it is rejected. Its compact winning sequence is LEA EAX,[ESI+EBX*8]; SUB EAX,EBX; CMP EAX,16. The signed-binary multiple-input fixture has no measured gain and grows by one timed byte; it is not selected for an installed profile. The common EDX initialization and ECX-to-EAX result wrapper for that timing fixture are excluded from its unconstrained functional proof and included on both sides of its timing.



All exact bytes, sample arrays, CPU identity and choices are in `generated-timing-v2`. The earlier pre-noise-aware ranking measurements remain in `generated-timing`; they are not overwritten. The catalogue contains **229 measurement rows**, including 28 empty-function instruction controls on each of five CPUs, whole-sequence encoding controls, two generations of automatic-fixture measurements, the independent 160 MHz component fixtures and five native-USE16 DIBENG comparisons.



The whole-sequence controls show why bytes alone are insufficient: replacing LEA+ADD with a shorter IMUL costs about 16 extra model cycles on the 386 and about 18 on the 486-class models. That control only compares GPR output; its flags differ and it is not an unconditional functional transformation. Five-byte and six-byte AND immediate forms tie in this fixture. ADD immediate length changes cost about two extra model cycles on the 386 in the tested layout. Individual measured costs are search guidance, not additive guarantees.



Intel documents register LEA and ADD execution entries as two clocks. IMUL uses multiplier-dependent early-out timing rather than a universal nine-clock cost. Those documented execution entries are distinct from prefix/decode/prefetch effects and from our emulator or Windows results. See the original [LEA](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm), [ADD](https://pdos.csail.mit.edu/6.828/2008/readings/i386/ADD.htm) and [IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) manual entries. No physical Intel or AMD hardware was benchmarked.



Documented Intel 80386 execution sums below exclude prefixes, fetch/decode, common wrappers and call/RET overhead. They are a theoretical reference, not physical Am386 timings. Sources: [MOV](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm), [MOVZX](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOVZX.htm), [shifts](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SAL.htm), [XOR](https://pdos.csail.mit.edu/6.828/2008/readings/i386/XOR.htm), [AND](https://pdos.csail.mit.edu/6.828/2008/readings/i386/AND.htm), [SUB](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SUB.htm) and [CMP](https://pdos.csail.mit.edu/6.828/2008/readings/i386/CMP.htm).



| Fixture | Documented execution sum before | After | Theoretical saving |

|---|---:|---:|---:|

| multiply 7 plus add and final CMP | 9+2+2 = 13 | 2+2+2 = 6 | 7 |

| XOR cancellation with final CMP | 2+2+2+2 = 8 | 2+2 = 4 | 4 |

| partial register zero extension | 2+3 = 5 | 3 | 2 |

| word shifts and mask with final CMP | 2+3+3+2 = 10 | 2+2+2 = 6 | 4 |

| three LEAs to one | 2+2+2 = 6 | 2 | 4 |



## Exception experiments and space accounting



Five standalone immutable register components retain original, strict and maximum binaries with closed entry manifests. The initial four profiles passed 1,536 three-way GPR/flags/stack comparisons; the 160 MHz profile reuses identical code hashes and has independent PIT results. Maximum components occupy 19 code bytes versus 24 for strict components: **five component code bytes per profile**, zero physical RAM pages. These are not complete Windows modules.



The real-IDT hidden lab passed **60 paired cases** across the five CPUs: TF tracing, execution breakpoints, instruction-fetch page faults and a separately faulted RET stack page. It records GPRs, flags, DR6/DR7, CR2, error code and segment state. The new debug traces may contain fewer events. RET recovery and final state remain equivalent under the explicitly tested private handler contract. This does not certify Windows handlers, SEH, unwinding or all asynchronous observations.



`catalog/space-accounting.json` marks every Windows region as still reserved: **zero Windows bytes recovered/reused, zero helpers reintegrated, zero trampolines eliminated**. Savings from overlapping proposals cannot be summed or spent as free space. Future reuse remains BSWAP first, XADD second, CMPXCHG third; CMPXCHG8B and INVLPG come afterward. No pre-existing helper is consolidated without reference and frequent-path cost checks.



## Reproduction and promotion status



Use the existing local dependencies and preserved source files. Core checks are `source/test_full_ssa.py`, `source/test_liveness.py`, `source/test_proof_cache.py`, `source/test_generated_machine.py` and `source/verify_return_faults.py`. `source/module_superopt.py` is a resumable bounded scan; `source/generated_timing.py CPU` refuses to overwrite a completed measurement directory. Repetition requires a new output revision. `source/export_research.py` produces JSON and `catalog/author-csv.mjs` authors and round-trip verifies the CSV tables with Artifact Tool.



The JSON retains original and alternative bytes, source hashes, addresses, SSA, liveness witnesses, solver query hashes, preconditions, counterexamples, rejected candidates and per-CPU estimates. CSV supplies one candidate/CPU or measurement per row. `catalog/CATALOGUE.md` provides a readable candidate index. Source and evidence revisions remain available; no ISO key or unattended identity is introduced.



Installation, boot, desktop, applications, sustained stability, execution-frequency profiling, full Windows exception validation and reproducible Windows throughput comparisons remain **pending** for R9. No experimental Windows variant is promoted. The active R6e ISO hashes are verified separately in `active-ISO-unchanged.json`. Unmodified CABs are not described as newly rebuilt or revalidated by this revision.

