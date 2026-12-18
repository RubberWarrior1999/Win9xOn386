# R10 — prioritized USE16 performance audit

This is a completed measurement and integration-feasibility audit, **not a new Windows ISO release**. The 22 locally proved alternatives are prioritized, all nine distinct instruction sequences were measured in their actual protected USE16 context, and Windows entry frequencies were obtained on isolated Am386 DX-40 FE/Me copies. No R10 transformation has been promoted into a Windows binary or ISO. SE's installed disk is unavailable, as confirmed by the user; its CPU measurements are complete, its Windows frequencies are unknown.

## Catalogue and priority

- [candidates.csv](catalogue/candidates.csv): 22 source alternatives, original/new assembly and exact bytes, source SHA-256, NE segment:offset, original file offset, all five measured CPU deltas, rank within the same source site, and conditional trace-weighted opportunities. Shared FE/SE sources expand into 27 OS-specific alternatives.
- [measurements.csv](catalogue/measurements.csv): 56 whole-sequence PIT comparisons: 45 priority comparisons, ten full-block path comparisons, and the rejected C7 variant. Raw 16-sample AB/BA results remain in their JSON files.
- [frequencies.csv](catalogue/frequencies.csv): 170 rows across ten completed Windows profiles. Unresolved module counts remain blank, never an invented zero.
- [helper-queue.csv](catalogue/helper-queue.csv), [resources.csv](catalogue/resources.csv), [allocation.csv](catalogue/allocation.csv): exact caller budgets, module-scoped resource ownership and all exclusions.

Best alternatives per site, in approximate **86Box model cycles saved per call**:

| NE site | Bytes | Am386 DX-40 | 486DX2 | DX4 | Am5x86 133 | Am5x86 160 |
|---|---:|---:|---:|---:|---:|---:|
| 98fe:gdi.exe 11:0x23ac | 8→11 | 8.00 | 10.00 | 9.97 | 9.95 | 9.92 |
| 98fe:dibeng.dll 1:0x9c3 | 7→10 | 8.01 | 10.00 | 9.97 | 9.95 | 9.92 |
| 98fe:dibeng.dll 3:0x2194 | 17→16 | 1.98 | 0.00 | 0.00 | 0.00 | 0.00 |

For DIBENG 1:09C3, the best body is `NEG AX; ADD AX,AX; LEA AX,[EAX+EAX*2]; ADD SI,AX`: 7→10 bytes. Its USE16 LEA requires the actual 67h encoding. The SHL variant saves about seven model cycles at the same ten-byte size; both twelve-byte two-LEA variants save about six and are lower priority.

For GDI 11:23AC, the best body is `LEA CX,[EDI+EDI*8]; ADD CX,DI; ADD AX,CX; SUB AX,30h`: 8→11 bytes. The other encodings occupy 12, 13 or 15 bytes and save about six model cycles on Am386. All alternatives preserve upper register halves. This site parses decimal registry DPI values; it is not the pixel drawing loop suggested by the module name. In the surrounding code Capstone 5 labels byte 98h as CWDE even in USE16; its architectural interpretation is CBW. That preceding instruction is not changed.

The 22 records passed nine fresh unrestricted Z3 comparisons of all eight 32-bit GPR parents and CF/PF/AF/ZF/SF/OF, plus 2,304 independent paired Unicorn USE16 executions. This proves local arithmetic state, not indirect-entry closure or whole-system safety. The original R9 CSVs and JSON remain unchanged.

## DIBENG 3:2194 integration

The 17→16-byte mask reorder saves about 1.98 model cycles. Writing only sixteen bytes into the old span is invalid: the old final C0h byte would execute. The spare byte is not certified free space until the enclosing layout and all affected references are repaired.

An exact seventeen-byte encoding using `66 C7 C6 imm32` was measured and rejected: it loses about 2.01 model cycles on Am386. Equal size and nominal MOV instruction-table costs do not establish equal total cost.

A second candidate reinvests the one-byte saving into an explicit disp16 on the existing store. It occupies exactly the original 29-byte window, has no NOP, additional operand access, trampoline or per-operation CPU selector, and preserves the window end. Its individual instruction addresses change under the Performance contract.

```asm
; Original: 29 bytes, NE 3:2194 .. 3:21B0
668BF0                MOV ESI,EAX
6681E6000000E0        AND ESI,0E0000000h
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_old
660D00000040          OR EAX,040000000h
668946E2   store_old:  MOV DWORD PTR [BP-1Eh],EAX

; Alternative: 29 bytes, identical end 3:21B1
66BE000000E0          MOV ESI,0E0000000h
6621C6                AND ESI,EAX
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_new
660D00000040          OR EAX,040000000h
668986E2FF store_new:  MOV DWORD PTR [BP-1Eh],EAX ; explicit disp16
```

The complete block saves about **2.01 model cycles when JNE skips OR**. When OR executes, the 0.034-cycle difference is one PIT tick per sample and is not a reproducible advantage. Both paths show zero saving on DX2, DX4 and both Am5x86 configurations, so their native layouts remain preferred.

The reordered prefix has a full-state UNSAT proof. The unchanged OR is reached with equivalent input on the same branch condition. Its AF is architecturally undefined: an additional conservative test with independent arbitrary AF choices is SAT and remains recorded, rather than being hidden by a liveness mask. It is not a concrete difference in the unchanged OR implementation. A separate all-state machine comparison passed 507 random pairs, including concrete AF behavior, and four operand-fault/restart pairs.

The standalone Am386 fault fixture executed twelve genuine #PF/IRETD retries, pairing both layouts and both input paths at two instruction-fetch page boundaries and one operand page. Saved GPRs/EFLAGS, error codes, pre-store data and final data agree. Restart EIP moves by one byte. Fetch CR2 also moves by one byte inside the same missing code page (13002h→13001h or 13001h→13000h); operand CR2 remains 8000h. The fixture repairs the page and resumes correctly. CS selectors match in their architectural low 16 bits; the unspecified upper padding of the 32-bit CS stack slot can differ. These are **accepted code-layout/padding differences in the fixture, not a Windows exception-handler certificate**. Unicorn translation-block fetch callbacks exposed pre-block state and differing decoder request widths, so they were explicitly rejected as architectural fetch-fault evidence.

The original 17-byte window has no declared entry, relocation source/target or known direct branch target inside it. This is insufficient for promotion: segment 3 contains 21 indirect transfers, and global indirect closure is not proved. A numeric 219Eh value in segment 10 belongs to a USE32 table context and must not automatically be treated as a pointer into segment 3. The expanded window also moves the store at 21ADh to 21ACh. All references, code-fetch recovery, any EIP-keyed Windows fixup, and CPU-specific loading still need closure. See [integration audit](DIBENG-2194-integration-audit.json), [block proof](block2194-proof.json), [real #PF observations](block2194-fault-ROM-r4/386/results.json).

## Windows frequencies and accumulated opportunities

All profiles use Am386 DX-40, 32 MiB, interpreted CPU, standard VGA and hidden windows. A small Win32 graphics program replaces the shell on newly copied HDDs. This is a bounded workload, not an Explorer/application mix. The retained installed disks predate a complete fresh R6e install; only the pre-existing R3/R6e DIBENG compatibility layer is overlaid for these profiles. No new arithmetic optimization is installed.

The private host profiler adds no guest memory access or modeled cycle charge in its opcode hook. It counts retired first instructions of the watched windows, with separate aborted attempts and no guest INT3/TF instrumentation. CS descriptors and at least 32 surrounding non-fixup bytes identify the loaded NE bodies. Exact-entry smoke tests counted 16,000 executions per variant. PIT calibration differed by at most one tick across 288 slots; it did not pass an assertion of perfect tick identity. Source, private build and calibration evidence are retained under `emulator/` and `host-profiler-smoke-r2.json`.

- **FE:** the controlled two-boot trace has 16 qualified GDI entries, eight in each boot. An independently repeated trace gives the same count. Best conditional GDI opportunity: about 127.93 model cycles over the two boots, or 3.20 microseconds at 40 MHz; about 63.96 cycles per boot. The observed text/font/cursor phases do not execute this parser.
- **Me:** the initial boot does not execute the eligible GDI parser; after four private DPI settings are written as REG_SZ `96`, the next boot executes it eight times. Repeating the scenario gives eight again. Conditional opportunity: about 63.96 model cycles, or 1.60 microseconds over that controlled trace. These settings and markers exist only in disposable guest copies.
- **DIBENG, FE and Me:** each direct-DIB profile observes seven qualified entries at 2194h and zero at the following OR, so all observed entries take the skip-OR path. However, all eight 32-bpp transfer calls return failure; this phase is **excluded from valid throughput weighting**. A diagnostic-only projection is about 14.08 cycles for the 29-byte variant, not a demonstrated successful graphics improvement. The successful post-load DIB8/font/cursor phases have zero qualified entries at 09C3h and 2194h. This finding applies to standard VGA and this workload; it does not establish zero frequency with DIBENG-based display drivers.
- **SE:** identical USE16 byte sequences have complete CPU measurements, but no installed disk is available. No FE/Me count is substituted for SE.

The CreateDIBSection-based first and second attempts stall in both private guest copies. Direct SetDIBitsToDevice workloads complete, with the 32-bpp failure noted above. The cause is not assigned to the active ISO without an independent original-emulator/installation control. Neither failed nor successful baseline profiles measure a patched Windows speedup. Projected cycles are `observed entries × measured microsequence delta`, subject to completed-block and integration preconditions; exception/initialization overhead is not silently credited as saved time.

## Resource allocation and helper priority

The binary integer model maximizes frequency-weighted measured savings, then breaks ties in the requested order **XADD, CMPXCHG, BSWAP**, then minimizes occupied bytes. It enforces source-window exclusion, module/segment ownership, contiguous cave size, non-overlapping placements and proof/frequency gates. Unknown inputs are excluded. Its implementation passed eight targeted constraint tests and 48 exhaustive-subset cross-checks. The actual SMT model is saved in [resource-model.smt2](resource-model.smt2).

There are **609 previously certified unoccupied bytes in 63 small regions**: 192 in 1394BUS and 11 in ACPI per system. Certification is scoped to the generated initializer arenas and exact recorded module hashes. These bytes cannot be pooled into one cave or borrowed by DIBENG/GDI. No newly proposed arithmetic/Boolean saving is counted as certified space. The current constrained optimum therefore selects zero deployable changes; this is not a claim that all remaining optimizations are exhausted.

The existing three WBEMCOMN XADD reintegrations and three ACPI CAS reintegrations are R6 work and are not counted again. The new caller-budget review finds **six exact-fit CMPXCHG payload opportunities in Me: four KS.SYS and two NIC1394.SYS**. Each reinvests a single byte into a zero displacement on the helper's existing first MOV memory read; address, segment, width and operand-access order remain the same. Four other KS payloads exceed their 23/16-byte budgets. No driver file is written: shared initializer ownership, full dispatch cost, Ring0 frequencies, existing non-faulting-RAM/IF contract and exception recovery remain unproved. BSWAP follows this queue; retained native/failure helpers and previously rejected memory-crossing fusions remain occupied or rejected.

New certified bytes recovered/reused: **0**. New helpers reintegrated: **0**. New trampolines eliminated: **0**. Physical size reduction or Windows throughput improvement claimed: **none**. This retains the Performance functional, atomicity, COW, stack, isolation and CPU-route requirements rather than promoting local algebra alone.

## Preservation, reproduction and limits

[preservation-verification.json](preservation-verification.json) verifies the three current R6e ISOs, both retained source HDDs, original R9 catalogues and shared emulator source/executable hashes. R10 writes only private test copies and its own evidence. Native CPU routes and previous media remain untouched. No QEMU work is introduced.

The exact instruction bytes, USE16 loader, all proof queries, workload sources, profiler build and integer solver are under `source/`, `superopt/`, `catalogue/`, `USE16-timing/` and `windows-profiles/`. Commands and a fresh-output reproduction helper are in [RUNBOOK.md](RUNBOOK.md). The private guest experiment directories are separate from the retained originals. Superseded private HDD copies can be rebuilt from their preserved preparation scripts and original source HDDs; cleanup records identify any deleted copies.

For byte-exact regeneration of any previously captured ISO, use the existing [recovery guide](../recovery-20261203/README-EN.md) and `../recovery-20261203/recover_iso.py`. The deduplicated store contains the original payloads and metadata for 31 releases. R10 has no additional ISO to regenerate and no unvalidated candidate should be silently overlaid on the active media.

## Primary timing references

Intel's [80386 LEA table](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm) gives two execution clocks and explains mixed address/operand widths. The [IMUL reference](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) describes variable early-out timing, and the [MOV table](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm) lists encoding-family execution costs. These nominal tables are separate from complete prefix/fetch/SIB/branch measurements. All numeric savings above are measured in the pinned 86Box interpreter; none is presented as a physical AMD/Intel measurement.
