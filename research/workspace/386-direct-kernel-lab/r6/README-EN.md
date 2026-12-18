# Windows 98 FE / 98 SE / Me — 386 optimization research R6 / R6e

This is an experimental research revision. R5, the earlier R6 prototypes and media remain intact. R6d adds a zero-growth ACPI initializer. No new BSWAP-pair fusion or Boolean rewrite is included in the media: the remaining exception, flag and entry proofs are prerequisites, not assumptions.

Latest deliverable: **R6e**, with three GLU arithmetic replacements per system. Earlier five-site builds are superseded by the final exception-aware review.

## Implemented changes and byte ownership

The replacement-ledger.json records each file, original/current hashes, sites, original bytes, runtime payloads and load entry. Every CPU choice is made during load for these new paths. A no-CPUID 486 retains its prior native route; the AC flag test distinguishes it from a 386. Old operation guards and helpers are retained when needed by native or initialization-failure routes.

- 1394BUS.SYS: 18 verified BSWAP entries per system (54 total) go directly to the existing 386 fallback after initialization. One executed CPU-dispatch hop per entry is bypassed. No BSWAP helper is inlined. The 355-byte initializer and its one-time links use 420 of 612 bytes of old selector padding per file. File growth: zero. The native 486 guards and operation clones remain unchanged.
- ACPI.SYS: one 24-byte caller loop per system is replaced at initialization by the existing protected OR body. MOV ECX,imm32 becomes LEA ECX,[absolute disp32], using its one spare byte without an executed NOP. The already relocated pointer is copied from the loaded helper. Three hot transfer edges per execution disappear. The R6d initializer uses 88 of 99 old padding bytes per file; no file growth. It saves/restores ES and temporarily sets ES=DS, clears DF only during copying, uses MOVSW/REP MOVSD, and restores all GPRs/EFLAGS/DF. The original 327-byte R6 initializer is retained as an earlier prototype. Full proofs assume the original flat kernel DS, resident stack/code and uniprocessor ordinary RAM contract; MMIO, DMA/NMI mutation and arbitrary fault handlers are outside that contract.
- WBEMCOMN.DLL: three helpers return in place. Native F0 0F C1 01 33 C0 (LOCK XADD [ECX],EAX; XOR EAX,EAX) has a dead old-value return. The 386 payload F0 01 41 00 33 C0 (LOCK ADD [ECX+0],EAX; XOR EAX,EAX) occupies the exact six bytes. The displacement consumes one real byte instead of an executed NOP. Single locked RMW, same DS address and defined flags. User mode receives no CLI. Load-time VirtualProtect failure keeps the preceding path. These files grow because new import/initialization metadata is retained; their single 31-byte known padding region cannot hold the complete initializer and imports.
- GLU32.DLL: three three-byte IMUL sites per system become three-byte LEA on a 386. The original instructions remain on disk and for 486+. The source/destination, relocation and fault-aware flag tests are recorded per site. Initialization metadata grows; no operation-local branch is added.

Across the three systems: six helpers inlined, 54 dispatch bypasses, 72 hot path transfer edges avoided (54 + 6x3). This is not 72 deleted trampoline bodies. No helper body is physically deleted or merged, no executed NOP is counted as removed, and six spare bytes are used by real encodings. BSWAP+ACPI startup code reuses 1,524 producer-owned padding bytes in six files with zero growth. Their 609 remaining padding bytes are not evidence that other arbitrary regions are free. CMPXCHG8B/INVLPG receive no new allocation in this pass.

## Occupancy and references

space-map contains baseline maps for 61 patched modules; matching producer metadata was recovered for 54. It identifies 1,557 selectors and 50,274 padding bytes. Those are candidate arena bytes, not blanket permission to overwrite them. Original guards/native clones and fallback bodies are active or conditional; potentially obsolete 386 paths are retained when native/failure/indirect references are unresolved. Repeated selector bytes are sharing candidates only; an extra hot JMP or CALL/RET is not accepted as a space saving.

Selected caves are checked against exact generated guard bytes, unconditional exits, direct targets, exports, fixups and literal RVA/VA pointers. The allocation proof is the closed patch producer's arena, not a claim to solve arbitrary computed addresses throughout Windows. Other alignment zeros, CC and NOP runs remain unclassified. Full indirect reachability is incomplete.

## Arithmetic and Boolean audits

The arithmetic inventory covers 5,498 unique source hashes and declared uncompressed PE/NE/LE/W3 code blocks. Linear decodes include inline data/firmware and are not all executable instructions. MUL and double-width IMUL remain unchanged without a complete high-half proof. plans-v4 contains generated addition/shift/signed chains and real encodings for encountered constants; the bounded grammar is not a global optimality proof. 145 same-size IMUL prototypes and three shorter candidates are semantically eligible within their recorded boundaries, before load-policy and workload integration. Eighty loaded-register cases still require dominance across all entries. Only the nine GLU sites above are integrated here.

The repaired synthesis passed 336,174 input comparisons across 3,909 shapes/encodings. A previous run caught an incorrect USE16 LEA assembled as an absolute address; the corrected 66/67 encodings are independently decoded/symbolically interpreted. No affected candidate entered an ISO. The multiply+sum review is also corrected for USE16, ESP index restrictions and destination-as-addend aliasing; all 13,181 windows remain candidates, not automatic fusions.

boolean-catalog proves 89 data identities with Z3 for 8/16/32-bit vectors: De Morgan, double negation, idempotence, absorption, complement, identity/domination, associativity/commutativity, distribution, XOR cancellation, implication/biconditional and BSWAP commutation. boolean-v2 scans unary mask/bit/BSWAP windows up to eight consecutive instructions, normalizes constants and partial-register widths, and stores SMT queries plus individual flag differences. Arbitrary nonadjacent auxiliary-register logic is not claimed exhausted. No Boolean byte saving is yet physically realized. Undefined flags require a later defined overwrite before any observer/fault; a redundant TEST/AND/OR/XOR is retained when its flags remain live. Memory, LOCK and concurrent operations are excluded from this register-only audit.

## BSWAP groups and exceptions

The bounded scan found 1,895 raw starts in 280 unique modules, 887 with the scan's boundary evidence, and 697 overlapping pair windows; 647 use the same register and 645 cross potential fault checkpoints. Boundary evidence is not complete indirect reachability. DIBENG and TCPIP candidates remain unapproved. VGA raw BSWAP matches do not establish genuine executable BSWAP sites. No NT4/XP/Server 2003 transformation is imported by analogy.

exception-checkpoints.json executes two rejection regressions: removing a normally dead BSWAP before a faulting MOV changes EAX at the same faulting EIP; sharing PUSHFD/POPFD across an access changes observable ESP. Final block equality and preservation of a store RVA alone are insufficient. Unknown x87/MMX/privileged instructions and debug/fetch boundaries also require separate proof. No unproved group is fused or helper flag-save scope widened.

## Validation and measurements

Selected initializer/block tests cover 386, no-CPUID 486, CPUID 486 and Pentium, relocated image bases, GPRs, EFLAGS/IF, live stack and target memory. New ACPI tests include 12,288 block comparisons, 24 initializers and 96 segment-aware initializers with ES deliberately distinct/nonflat and DF set. BSWAP uses 3,456 block comparisons plus 24 initializers. XADD uses 2,704 block and 768 initializer comparisons. Equivalent-encoding tests cover 76 pairs/608 comparisons, six permission-fault cases and three modeled COW retries in nonflat segments; COW/SMP behavior is not universally proved by Unicorn.

The first table below is actual Am386 DX-40 PIT timing of 500 executions of each changed block. Common harness overhead is included; startup links run once outside the timed loop. The second is a synthetic mask-calibration test: AND EAX,0xffff; AND EAX,0xff becomes AND EAX,0xff, 1,000 calls per sample, 16 samples per variant. It is not a changed Windows site. CPU clocks/boards and emulator hash are in the raw results. Longer displacement-zero and no-index SIB ADD forms were measured independently: both gave the same 789-tick median as the short ADD in this interpreter fixture.

Intel nominal register execution clocks: logical ops/ADD/SUB/LEA 2, immediate SHL 3. IMUL timing is variable; use the manual's operand-form ranges and printed early-out formula. Intel tables assume prefetched decoded instructions with no waits. 86Box source timing charges are a different model; the local source tree is independently changing, so source hashes alone do not prove the executable's build provenance. PIT-derived emulated cycles are also separate from measured Windows GetTickCount throughput.

Actual FE and Me clone boots completed and LoadLibrary verified all three loaded GLU replacements. Their baseline installed disks predate the full R5 media; optional absent/unloaded drivers are not certified by the boot. No full R6e fresh installation or ACPI/1394 hardware workload is claimed. SE's installed disk was not found after another Downloads/Drive search; its ISO was regenerated, but an installed SE workload remains outstanding. Earlier FE VGA drawing times were all identical; Me differences were within one 5 ms tick and inconsistent. No whole-Windows speedup is established.

## CAB and ISO validation

Each changed logical CAB folder is rebuilt with its original names, continuation relationships, file ownership and offsets adjusted for growth/shrinkage. FDI extracts every member of every changed folder, including unchanged members. Complete main-media before/after extraction is tracked below; reserved-header CABs are checked separately. Me CATALOG.CAB has a non-MSCF signature and is a byte-preserved passthrough, not an extractable CAB. R6e composes the complete R6 check with full verification of the subsequent ACPI, compact-import and strict-GLU changed folders. A host FDI pass is not Windows Setup.

The final R6e ISO-build.json validate every prior file in ISO9660 and Joliet and preserve the interactive 1.44 MB El Torito image exactly. Identity fields and keys remain interactive. R5/R6 media are retained. R6e ISO filenames explicitly say experimental. Use the hashes in media-e/ISO-build.json; no installed originals were modified.

| Block | Old PIT ticks | New PIT ticks | Ratio |
|---|---:|---:|---:|
| BSWAP | 3578 | 1192 | 3.002x |
| XADD | 3474 | 789 | 4.403x |
| CMPXCHG caller / ACPI | 3847 | 1162 | 3.311x |

| CPU | Old PIT ticks | New PIT ticks | Time reduction |
|---|---:|---:|---:|
| Am386DX 40 | 1252 | 1192 | 4.79% |
| i486DX2 66 | 270 | 252 | 6.67% |
| iDX4 100 | 181 | 169 | 6.63% |
| Am5x86 133 (P75) | 136 | 127 | 6.62% |

| System | MSCF cabinets | Member instances | Status |
|---|---:|---:|---|
| 98fe | 71 | 6491 | passed |
| 98se | 77 | 6980 | passed |
| me | 24 | 6670 | passed |

## Files and reproducibility

replacement-ledger.json gives the concrete bytes/sites/hashes. timing-summary.json separates timing layers. CAB-complete-summary.json records coverage and pending systems. The JSON reports, SMT queries and source directory preserve the evidence. Source scripts depend on the retained R2–R5 manifests, stock trees and local Python libraries; the source bundle is not a self-contained Windows distribution. Failed attempts are retained: USE16 synthesis, early screenshot before a frame, CMOS/A20 timing setup, the first Z3 adapter, and ACPI packing/ES revisions. Counts of comparisons are exact; no complete historical count of every manual attempt is invented.

References: [Intel 80386 manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [Z3 bit-vectors](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/), [Microsoft CAB specification](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).

## Compact DLL metadata and final audit coverage

R6d moves the new import descriptors immediately after each existing initializer, preserving import symbols/order and updating both VirtualProtect call operands. The former 4 KB reservation was never executed. Six DLLs are each 4,096 file bytes smaller than R6/R6c: 24,576 bytes reclaimed, with no extra hot instruction, selector or call. There are 1,536 initializer comparisons across these compact DLLs, plus successful actual FE/Me LoadLibrary tests. File size still grows relative to stock/R2 because metadata is needed: stock GLU has only 242 tail bytes in a discardable non-executable relocation section; WBEM has no raw tail and only 31 known selector-padding bytes. Those regions are not repurposed by changing native permissions. New file-alignment padding is distinguished from recovered old space.

The unary audit completed all 5,498 modules with zero parse errors: 145,427 overlapping windows, 18,976 with the recorded changed flags killed, and 6,117 with NE/LE boundary evidence. These counts are not approved substitutions. The cross-register pass completed the same modules with 458 windows: 328 idempotence, 53 XOR cancellation, 72 repeated TEST/CMP and five absorption cases. It found no matching adjacent bit pairs or five-operation De Morgan patterns; the 18 data/CF and 24 De Morgan flag theorems are a checked candidate library. Thirty-two universal mask-normalization theorems allow concrete proofs by composition instead of redundant solver queries. Other indirect/nonadjacent dataflow remains open.

Reducing DLL size moved a compressed-frame cut. The first FE CAB attempt omitted a member during extraction and was rejected before creating R6d media. Nearby cuts were tested against every folder member; corrected cut 60 passed GLU and 61 passed WBEM. All 137 final changed-folder members pass. The complete earlier main-media check covers 20,141 member instances in 172 MSCF CABs, and the ACPI delta covers another 242 changed-folder instances.

The first ISO named R6b was detected by independent payload checks to contain stale R6 CABs and is superseded. R6c corrected that selection; R6d adds compact imports. Use R6e and iso-payload-R6e/verification.json. Older artifacts remain intact.

Final encoding validation covers 29,401 binary-candidate shapes plus 108 synthetic bit-library shapes, 29,509 total, and 1,062,324 full-register/projected-flag comparisons. Both inventories were complete. No extra operand memory access occurred. The proof index resolves all 171,245 references to 30,188 distinct proofs, with no missing IDs. In early reports, a field named smt2_sha256 was a recipe-based proof identifier; boolean-v2/proof-index.json supplies the actual query digest and preserves the original evidence. Final byte occupancy, including the new GLU modules, is in 64 space-map-final module files.

## Final exception-aware correction: use R6e

The earlier R6–R6d GLU initializer selected five sites using an ordinary flag proof. Final cross-checking against the stricter fault-aware analysis rejected RVA 0x16FF8 and 0x1704E (94200 and 94286): their following ADD EAX,[EBP+0xC] can fault before overwriting EFLAGS. Concrete original-byte tests show the same EIP and EAX but different CF/OF. R6e does not change those two IMUL-by-3 instructions. It keeps only IMUL-by-5 at RVAs 0x13646, 0x1364C and 0xF4ED, three per system/nine total. The combined final runtime image, with all three replacements active, kills every changed status bit before an operand/privilege fault and remains on one executable page until the overwrite. The two withdrawn sites also remain unchanged in all 768 initializer scenarios. Strict R6e FE/Me LoadLibrary tests check all three replacements. The previous five-site Windows loads proved loading, not intermediate-fault equivalence; those images are retained for history and superseded. Asynchronous debugger/breakpoint context reconstruction remains outside the certification. Existing R5 changes are retained as a baseline, not retrospectively certified for every exception state.

The final SE disk search additionally inspected 105 large images and 248 HDD configuration references with FAT16/FAT32 readers; no SE installation was found. Final R6e GLU CAB reconstruction verifies 76 further changed-folder member instances.
