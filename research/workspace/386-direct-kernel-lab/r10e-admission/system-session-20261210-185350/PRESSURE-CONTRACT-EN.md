# Memory pressure: deeper composition and a new candidate

These controls execute original Me VMM instructions in Unicorn. No new Windows handler ran and no real PTE was repaired. ISOs and protected references remain unchanged.

Fourteen new scenarios execute worker `1:E35B`, helper `1:10228` and the simple branch of `1:C22D`. Two cuts remain explicit: the response from `VCache 048B:0012` and the internal effects of `1:BF13` beyond its ABI. Another48 controls compose these bodies with PageCommit and the original PageLock. Initialization, frame-in, the recursive aperture and the selected PTE branch are still fixture inputs.

The return value does not describe all effects. Partial progress can leave bookkeeping and synthetic PTE-word changes before a later zero return. An invalid provider response clears `1:6684`; E35B subsequently decrements it, producing `FFFFFFFF` in the fixture. This is not classified as a Windows defect: actual provider behavior and invariants remain open. A Boolean return stub cannot certify the complete state.

Three SMT queries returned UNSAT and two negative controls returned SAT. One counterexample prevents unconditionally replacing two SUB instructions and JBE with a comparison against a sum: the second SUB overwrites CF, and earlier wraparound matters. Concrete inputs and the counterexample regression are retained.

A seven-byte Performance candidate emerged from this path:

| Field | Original | Alternative |
| --- | --- | --- |
| Logical region | VMM object1, E363h–E369h | Same region |
| Bytes | `8B C7 4F 85 C0 74 2F` | `85 FF 8D 7F FF 74 2F` |
| Instructions | MOV EAX,EDI; DEC EDI; TEST EAX,EAX; JZ E399 | TEST EDI,EDI; LEA EDI,[EDI-1]; JZ E399 |

JZ remains at E368h and the following memory INC at E36Ah. Two SMT proofs establish defined flags, EDI, branch condition and EAX reconvergence under explicit liveness. A SAT witness retains the intermediate EAX difference: this is not a Strict candidate. TEST leaves AF undefined in both paths; no additional architectural AF definition is promised.

Fourteen execution pairs in the deeper fixture have equal final registers, flags, memory and cut events. Four additional pairs inject read/write faults and restart from the saved pre-instruction context; permission repair occurs outside the invalid-access hook. EAX differs while dead at two points and reconverges before its use. These are synthetic restart controls, not Windows exception-recovery certification.

The previously qualified graph records one known block entry, the back edge from E391h, and no known interior entry, fixup target or code read within these seven bytes. The module retains102 unresolved transfers. The signature is absent in FE/SE; this candidate is not transferred to their VMMs.

The 80386 manual assigns two cycles each to register [MOV](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm), [DEC](https://www.scs.stanford.edu/05au-cs240c/lab/i386/DEC.htm), [TEST](https://www.scs.stanford.edu/05au-cs240c/lab/i386/TEST.htm) and [LEA](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LEA.htm). Their theoretical sum falls from six to four, excluding the common branch. These are not measured cycles or achieved performance.

The new local bank prepares A/A, B/B and A/B, zero/nonzero inputs and alignments0/3. It retains the JZ displacement2Fh, adds common fixture terminals and never executes the INT3 gap. Twelve controls and576 slots passed in RAM with synthetic I/O. Native PIT on five profiles remains pending behind Me12 and the original pending banks.

The prepared memory observer passed ten provenance, byte, fixup and absent-page controls. It can bind services and up to ten VMM sites without forcing page-in. It has not produced any Windows frequencies. The active Me12 bank is not repurposed to invent those counts.

Status: no admission, file-byte recovery or Windows patch. Global entries/observers, live bytes/residency, Windows recovery, frequency, native timing and regressions remain open. Evidence resides in this session's `VMM-pressure-*`, `VMM-PageCommit-through-cache-worker-controls.json`, `pressure-loop-PIT-*` and `live-memory-observer-qualification.json` files.
