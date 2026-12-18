# User-mode CMPXCHG review: Windows 98 FE, 98 SE and Me

Date: December 2, 2026. Result: **zero additional Windows instruction sites changed**. The **386 ISA R3** ISOs remain current and their hashes were verified. This review expands and corrects the analysis; it does not create a media revision without binary changes.

## Scope and analysis corrections

All executable PE sections in the existing inventory were searched for raw 0F B0/B1 bytes, alongside direct calls to recognized CAS helpers and InterlockedCompareExchange imports/thunks. There were 20300 raw matches in 197 PE modules treated with user-mode restrictions. Of these, 19,868 overlap HIGHLOW relocation fields and six lie in declared PE directories; they are not accepted rewrite sites. The remaining 426 matches have per-RVA, per-SHA-256 decisions in site-decisions.json.

An entry/export/direct-flow pass reached 55 CMPXCHG matches and identified 53 matches inside other instruction operands. Another 318 were not established by that flow. This is bounded static evidence: failure to reach a site does not prove data, and reaching it from an export does not establish every use. Exact helper patterns and known functions have separate supporting evidence. No module exhausted this pass's budget.

Seventeen helpers/thunks and 50 calls were recorded. Of fourteen regions with backward branches, nine initialize a link before publishing a node, two search slots holding a count, and three crossed a function boundary rather than forming a valid local retry loop. The EBP-frame SHLWAPI helper variant was added. cdecl/stdcall and actual callee stack cleanup are recorded separately.

Code segments in 1645 NE modules were also searched, respecting USE16/USE32: 6388 segments, 45595623 bytes and 246 raw matches. NE-review.json retains segment, mode and context. These hits are not automatically promoted to executable instructions; segmented entries and driver-generated code are not completely proven.

PE Subsystem=NATIVE **does not establish execution privilege**. Me's MTXDM.DLL is treated as a user DLL and must not receive CLI. No MTXDM binary rollback is required by this correction: the new R2/R3 CLI alternatives belong to ACPI/NTKERN, not that DLL. SYS/VXD/PDR/MPD files are excluded from the user category; other extensions retain the no-new-privileged-instructions restriction.

## Existing replacements retained

- SE/Me MSJAVA.DLL: fixed-value exchange retries already use XCHG on the 386 path. They do not recompute an arithmetic update or implement an additional algorithmic condition.
- FE/SE/Me WBEMCOMN.DLL: XADD with a discarded old value already uses LOCK ADD. This is an XADD conversion, not a new CMPXCHG conversion.
- KERNEL32!InterlockedExchange already uses XCHG in all three originals. InterlockedCompareExchange remains conditional; a reusable CAS helper cannot globally become an unconditional exchange.
- The selector remains: 386 uses the fallback; a non-CPUID 486 is distinguished through AC and keeps native instructions; CPUID-capable 486 and Pentium use the native path too. No user CLI/STI is introduced.

## Rejected candidates with counterexamples

| File and RVA | Rejected replacement | Demonstrated difference |
| --- | --- | --- |
| SE ODBC32, 0x8494 | LOCK INC | If 0x3fe changes to 0x3ff just before the atomic update, the original rechecks the limit and leaves 0x3ff; INC writes 0x400. |
| SE ODBC32, 0x84fc | XCHG zero | If 1 changes to 2 before updating, the original preserves 2; XCHG clears it. |
| Me MSDART32, 0x1ef2 | XCHG followed by link initialization | A reader can observe a published node with an uninitialized link even when final memory matches. |
| SE ODBC32 0x22459 / Me 0x2ca29 | XCHG one | The slow path calls InterlockedIncrement on the same field: 2 is reachable. CAS 0→1 preserves 2; XCHG changes it to 1. |
| Me SHLWAPI, 0x2af72 | XCHG global buffer | The loser calls LocalFree on its candidate buffer. Publishing it unconditionally would leave a dangling global pointer. |

rejected-replacements-tests.json records the five counterexample families. Original binary slices and deliberately naive candidates execute in emulator memory; **none of those candidates was applied to Windows files or ISOs**. The SHLWAPI test checks the pointer and reads the original LocalFree branch; it does not emulate the Windows heap.

Other ESSHARED/ODBC/MTXDM operations have state checks, bitfields, waits and slow paths. MSADCE/MSADO15/MSADOMD/MSADRH15/MSJRO/SQLOLEDB and related linked-list paths retain initialization-before-publication ordering. An ignored return value alone does not make a conditional write equivalent to an unconditional one.

## New tests

User mode is entered through IRETD with DPL 3 GDT descriptors, not a CS label assignment without a privilege transition. CPL=3, IOPL=0. Control probes confirm CLI/STI/HLT raise #GP(13), and POPFD cannot clear IF.

| System | Actual binary | Comparisons |
| --- | --- | --- |
| 98se | MSJAVA.DLL | 4096 |
| me | MSJAVA.DLL | 4096 |
| 98fe | WBEMCOMN.DLL | 4096 |
| 98se | WBEMCOMN.DLL | 4096 |
| me | WBEMCOMN.DLL | 4096 |

Total: **20,480 actual-binary comparisons**. They cover four CPU profiles, two flag states with IF clear/set, four alignments, boundary values and a modeled memory update before the atomic operation. Fixed exchanges are forced to fail their first original CMPXCHG and retry. GPRs, EFLAGS, target memory and live stack are compared. Tested binaries are still those used by R3; their hashes are in CPL3-tests.json.

There are also 3,456 synthetic comparisons for INC/DEC/ADD/SUB/AND/OR/XOR/NOT/NEG/BTS/BTR/BTC with dead full-value results, plus 864 BTS/BTR/BTC comparisons explicitly returning the previous bit through CF: **4,320 synthetic comparisons** total. These templates are not additional Windows patch sites. Live registers/flags/locals, variable bit indices, MMIO targets and algorithm conditions require separate proofs.

Disassembly of 358 explicit generated user PE blocks, 10,721 instructions, found no CLI/STI/HLT. This covers guards and explicit R2/R3 fallback bytes. Empty v2 fallback-copy fields refer to older runtime helpers and are not counted as fully audited helper bodies; NE/LE are outside this specific manifest check.

## Artifacts, reproduction and limits

All three R3 ISO hashes remain exactly unchanged. No cabinet or media rebuild is needed because no additional instruction change was justified. These reports, the R3 README files and source/documentation archive are updated. ISO-unchanged.json and summary.json identify the media. No personal identity or product key is added to the media.

Sources are in source/: run win9x-user-cas-audit.py, win9x-user-boundaries.py, win9x-user-cpl3-tests.py, win9x-user-bit-results.py, win9x-user-counterexamples.py, win9x-user-privilege-audit.py and the finalizer. Auxiliary scripts preserve reproducible partial corrections. Existing lab originals, manifests and Python dependencies are required.

There were no new 86Box boots or full installations in this review. Unicorn does not model the full Windows scheduler, exception dispatcher or devices here. Indirect imports/callbacks, generated code, nested optional containers and unresolved boundaries prevent claiming every path in every component has been proven. Existing conditional algorithms and runtime handling are retained instead of blind rewrites.

API semantic references: [InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange). Specific sites and outcomes come from hash-identified local files; current API documentation is not used to infer historical API availability.
