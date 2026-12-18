# Further indirect-flow and fixed-constant CAS review: FE, SE and Me

Date: December 2, 2026. All three systems received further analysis. **No additional Windows binary or R3 ISO instruction change was applied.** This pass identifies data misread as instructions and separates candidates from proven replacements.

## Indirect paths and pending byte matches

The pass covers 126 PE modules with previously unresolved sites, 105 candidate NE modules and 44 LE drivers. The consolidated inventory contains 811 positions: 426 PE, 246 NE and 139 LE. site-status.csv/json records files, RVAs/segments/objects and source SHA-256 hashes.

PE-indirect.json records entry/export, initial-pointer, conservative local register and relocated-table flows. HIGHLOW address-taken targets have a separate evidence tier: pointers into .text can point to data. PE-literal-pointers.json adds callback addresses constructed as literals, including EXEs without relocations. Reaching bytes under a pointer hypothesis alone does not authorize rewriting them.

The NE tracer now preserves the adjacent offset when applying a **selector-only** fixup rather than sending every far call to segment offset zero. Nine actual far instructions, three per system, validated offset preservation in segmentation fixtures. It identified 119 matches inside other decoded instructions and 22 overlapping loader fixup fields; 93 of the former have entry/internal-transfer context and 26 only address-taken context. Bounded CS word tables require an index proof. WIN87EM's 0..12 dispatch was checked with 42 cases across the systems, including the index-13 rejection. This does not resolve every internal floating-point-emulator path.

The LE pass follows DDB entries, service tables, internal fixups and indirect pointer cells, treating four bytes after INT 20h as inline service data. Indexed references with unproved bounds remain candidate target sets.

### 92 matches with demonstrated data roles

| Group | Matches | Evidence |
| --- | ---: | --- |
| SMC8100, T20N3, T30N3, CTNDW | 41 | Original firmware readers/decoders/checksum slices with stubbed hardware helpers. |
| SE/Me DSOUND3D | 40 | CafBiquadCoeffs data export, DSOUND symbol resolution and four-byte coefficient reads. |
| Me DPVVOX | 10 | Two 321-entry cosine tables; all 642 values checked and ten opcode matches loaded as floats with codec instructions. |
| Me SCSIPORT | 1 | The apparent BSWAP ESP spans the last byte of a six-command table and the following CC padding; all 256 reader inputs passed. |

The nine T20N3/T30N3/CTNDW fixtures produced exactly their expected 24,576 payload bytes per fixture; two SMC fixtures read their 8 KiB checksum block. No actual I/O occurred. DSOUND3D's forty reads use an original Me consumer slice: 28 with its own table and 12 as a cross-version SE-format fixture. Native SE DSOUND also resolves the same symbol; the cross-version fixture is not presented as a complete SE audio-engine run.

KERNEL32!InterlockedCompareExchange was tested through actual export pointer slots in CPL 3/IOPL 0: six landings across FE/SE/Me, covering initial and selected CAS-helper targets. Only export-to-helper transfer was tested, not the full Windows kernel-service dispatcher. Five additional ADO/JRO conditional operations were compared against a same-size MOV/XCHG candidate in ten cases: returned values can agree while the memory update is wrong.

## CAS writing zero or another fixed constant

This is a separately requested check. It covers register/local-spill constants, arguments at fifty user helper/import calls and 105 driver CompareExchange calls, including 64-bit variants that cannot become 32-bit XCHG. Bounded constant propagation generates candidates; an assignment on one path does not prove dominance on every loop iteration.

There were seventeen inline user candidates; two were DPVVOX cosine data, leaving fifteen conditional ESSHARED/ODBC/MTXDM operations with zero or 0x400. Seven helper calls have a constant exchange argument, zero or one; some are not loops. The exchanged value is distinguished from the comparand: PUSH 0 followed by PUSH 1 can mean compare with zero and write one.

| Case | Review decision |
| --- | --- |
| ESSHARED/ODBC/MTXDM, 0 and 0x400 | Retry regions retain count/state checks, waits or algorithm conditions; no unconditional exchange rewrite. |
| ODBC slots, constant 1 | Slow path increments the same field, so 2 is reachable; XCHG 1 would destroy it. |
| KSCLOCKF/KSPROXY/KSTVTUNE | Conditional 0/1 calls were found, but a closed state domain permitting replacement was not established. |
| HIDCLASS, constant 1 | Code explicitly distinguishes states 0, 1 and 2; it is not a proven Boolean state. |
| ACPI/KS | Loops have state, additional effects or path-dependent desired values. A constant on one path is insufficient. |
| Me NTKERN, 0xabac929c | Fixed marker in a conditional operation without a pure retry loop. |
| Me RT.SYS zero, RVA 0x1e96 | Interesting list-drain candidate, not adopted pending its callers' concurrency contract. |

RT.SYS's six direct head-field references and two direct drain callers were followed; the producer publishes nodes with CAS. The experimental XCHG variant agrees without interference and when a producer inserts before the first atomic attempt. If the head instead becomes zero there, the original retains the previously observed list in ESI while the candidate selects zero. A single-consumer/serialization contract excluding that case was not established. The original algorithm is retained rather than optimized under an unverified assumption.

CompareExchange(ptr,0,0) was also tested explicitly: it preserves nonzero memory while XCHG zero clears it. This is a counterexample to converting every constant write without examining the comparison.

### When XCHG does work

A pure retry with stable address, stable constant and comparison used only for retry can use XCHG and return the old value. There were **6,912 synthetic comparisons in CPL 3/IOPL 0** for 0, 1, -1, 0x400, 0x80000000 and 0xabac929c, comparing registers/flags/live stack/memory, alignments and pre-atomic interference. Observable successful-CAS flags are reproduced. These are templates, not additional Windows patch sites.

Existing fixed-exchange conversions in MSJAVA and NTKERN also support callers passing constants. The 386/486+ selectors, user-mode handling and incoming IF restoration in protected kernel helpers remain intact. No experimental instruction variant from this follow-up was written into Windows.

## Remaining work and media

The consolidated inventory retains 11 unresolved PE, 105 NE and 58 LE positions, with another 293 tentative pointer-flow contexts recorded separately. These are byte matches or hypotheses, not that many demonstrated incompatible instructions. Remaining cases include ATI graphics templates/tables, callbacks and audio/other program matches without sufficient reader or entry evidence. There is no claim of exhaustive conversion of every driver or nested optional container.

All three R3 ISO hashes remain unchanged (ISO-unchanged.json). Reports, sources, bilingual documentation and the existing ZIP are updated. There were **zero new 86Box boots or installations** in this review. Isolated instruction/data fixtures and stubbed hardware helpers do not replace complete device or Windows scheduler tests.

Reproduction requires the existing lab's originals and Python dependencies. source/ contains PE/NE/LE/literal tracers, firmware/audio/selector/dispatch fixtures, constant checks and the finalizer. win9x-fixed-cas-audit.py derives the general scanner from the zero scanner; both are included under fixed-cas-review/source. Temporary decoded-instruction caches are not packaged; the PE tracer regenerates them.

Primary format/API references: [Open Watcom NE structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h), [Wine NE loader](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/ne_segment.c), [InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange). Specific files and findings come from hash-identified local evidence; current API documentation is not used to infer historical API availability.
