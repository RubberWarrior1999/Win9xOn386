Post-audit cleanup note: superseded images were removed on December 4, 2026. Strict references remain byte-exactly recoverable from compressed archives. See [the ledger and recovery instructions](../cleanup-20261204/README-EN.md) before repeating preparers that expect historical disks.

# Independent superoptimization family: DIBENG 386 recipes

The corrected graphics comparison passed 49/49 pairs on Am386 and Cx486DLC, with 8/8 phases and zero API errors in all four original/repaired trials. This research began after that result. No new optimization is installed in Windows or integrated into an ISO.

## Contract and map

The catalogue covers 32 original 386-compatible recipes and their ten native BSWAP partners. Offsets below are in segment 5, USE32. No NE fixup overlaps the bytes of these 32 recipes; consumer code does contain fixups, including KERNEL.#178 `__WINFLAGS`. Table 35B7–365F and words 365F/3663/3667/366B remain protected.

Recipes 2,5,8,11,19,22,25,28,38,40 are selected over their native partners by `(__WINFLAGS &4)!=0`. Observed values were 0825h on Am386 and 0829h on Cx486DLC. Other recipes include shared paths; globally replacing recipe 0 would also change the 486. Future integration therefore needs an independent 386 table/generation path selected at load/generation time, retaining the native table. No per-pixel selector is added.

The catalogue records complete inputs/outputs, partial-register reads/writes, flags, segments, accesses, fixups and overlaps. Observed combinations come from real copies and complete emitted objects, not linear-disassembly matches. Bridge 5:E5 (`66 CB`) transfers control to the executable alias of object 19, normally 0934h; generated code exits by a far jump to 5:E7. Consumers and loaded bytes are recorded in JSON.

| Recipe | Source | Bytes | Original encoding | Generations/copies | Qualified entry fetches |
|---|---|---:|---|---:|---:|
| 0 | `33DD` | 6 | `26890783c704` | 366 | 31079 |
| 1 | `33DD` | 8 | `26890783c7048bc3` | 0 | 0 |
| 2 | `34D7` | 12 | `8b0683c60486c4c1c01086c4` | 2 | 32 |
| 4 | `3577` | 5 | `8b0683c604` | 119 | 9952 |
| 5 | `3523` | 13 | `668b0683c60286c4c1c01086c4` | 0 | 0 |
| 7 | `3581` | 6 | `668b0683c602` | 19 | 304 |
| 8 | `34FD` | 12 | `8b1e83c60486dfc1c31086df` | 0 | 0 |
| 10 | `3577` | 5 | `8b0683c604` | 0 | 0 |
| 11 | `354D` | 13 | `668b1e83c60286dfc1c31086df` | 0 | 0 |
| 13 | `33E5` | 6 | `26892f83c704` | 1 | 16 |
| 14 | `33E5` | 8 | `26892f83c7048bc3` | 0 | 0 |
| 15 | `33ED` | 7 | `6626892f83c702` | 19 | 304 |
| 16 | `33ED` | 9 | `6626892f83c7028bc3` | 1 | 16 |
| 17 | `3698` | 6 | `26890783ef04` | 0 | 0 |
| 18 | `3698` | 8 | `26890783ef048bc3` | 0 | 0 |
| 19 | `34E3` | 12 | `8b0683ee0486c4c1c01086c4` | 0 | 0 |
| 21 | `357C` | 5 | `8b0683ee04` | 0 | 0 |
| 22 | `3530` | 13 | `668b0683ee0286c4c1c01086c4` | 0 | 0 |
| 24 | `3587` | 6 | `668b0683ee02` | 0 | 0 |
| 25 | `3509` | 12 | `8b1e83ee0486dfc1c31086df` | 0 | 0 |
| 27 | `357C` | 5 | `8b0683ee04` | 0 | 0 |
| 28 | `355A` | 13 | `668b1e83ee0286dfc1c31086df` | 0 | 0 |
| 30 | `36A0` | 6 | `26892f83ef04` | 0 | 0 |
| 31 | `36A0` | 8 | `26892f83ef048bc3` | 0 | 0 |
| 32 | `34C0` | 2 | `8be9` | 0 | 0 |
| 33 | `34C2` | 2 | `8be8` | 0 | 0 |
| 34 | `33D7` | 3 | `268b0f` | 22 | 608 |
| 35 | `33DA` | 3 | `268b07` | 0 | 0 |
| 36 | `3351` | 4 | `66268b0f` | 8 | 128 |
| 37 | `3363` | 4 | `66268b07` | 0 | 0 |
| 38 | `358D` | 15 | `8bc80facd8088bd986c4c1c01086c4` | 1 | 0 |
| 40 | `35A6` | 11 | `0facd80886c4c1c01086c4` | 1 | 0 |

The last two columns refer to the corrected original FE/Am386 workload. Entries include retries and loop backedges: they are not retired instructions or completed calls. Zero means unobserved in this workload. Windows runtime measurements are from FE; SE and Me have maps and structural checks, not fabricated boot tests.

[Catalogue, inputs/outputs, CPU predicates, fixups and combinations](recipe-superopt/family-catalog-context.json).

## SSA, Z3 and synthesis

The model uses bit vectors and byte-addressed memory, retaining full parents of AX/AL/AH and other partial registers. It compares access addresses, segments, widths and order, plus defined registers/flags before every possible operand fault. DF=0 is explicit for LODS/STOS. AF after AND/OR/XOR and undefined shift flags are not treated as guaranteed zeros. A local proof never independently authorizes a template edit.

Permutation search exhausted 209 states of its declared grammar: low-byte XCHG plus 8/16/24-bit rotates and shifts. Original XCHG–ROL16–XCHG retains the 7-byte/9-documented-cycle minimum in that grammar; this is not an all-ISA optimality claim. Z3 also rules out a purely affine 32-bit LEA/ADD/SUB/SHL chain for BSWAP. Partial writes, masks and non-affine operations are outside that impossibility result.

Recipe 38 has an exact 15-byte alternative without NOP: `MOV ECX,EAX; XCHG EAX,EBX` using two-byte ModR/M, `SHLD EAX,EBX,24`, then the byte permutation. Z3 preserves complete registers and defined final flags. It is rejected for speed: approximately one extra Am386 cycle and two extra 486-control cycles in the emulator.

LODS saves bytes and about one Am386 cycle, but isolated replacements fail the flag contract. The permanent load-followed-by-store counterexample exposes a difference before a memory fault even when final registers look correct. Candidates survive only when their enclosing block converges before the next relevant observation point.

## Complete blocks and prototypes

- `retired-original-am386`: 417 snapshots, 0 dropped, 0 changed fetch windows, 0 out-of-snapshot fetches.
- `original-dlc`: 419 snapshots, 0 dropped, 0 changed fetch windows, 0 out-of-snapshot fetches.

Counts qualified by the post-opcode callback: {"objects": 417, "retired_instruction_total": 1798228, "aborted_instruction_total": 25806, "partial_REP_chunks": 0, "completed_generated_function_exits": 417, "retired_entry_instruction_count": 9980, "post_callback_unaccounted_fetches": 0, "projected_cycles_if_microcost_transfers": 64928, "projected_cycles_for_compact_prototypes_only": 64928, "projection_is_not_measured_Windows_speedup": true}.

The post-opcode counter separates completed instructions, aborts and partial REP chunks. Terminal far-jump completions are counted separately from loop-entry backedges and generations. Cycle projections exclude the still-unknown generation selection/compaction cost; they are not measured Windows improvements.

There are 157 private prototypes, each 4–32 bytes shorter. The sum 1024 counts successive generations in a reused buffer, not simultaneously freed memory. Instruction boundaries, branches and address maps were checked without executed NOPs. These bytes are not yet certified reusable space.

Measured example: a real 32-pixel kernel shrinks from 32 to 27 bytes by replacing `MOV ES:[EDI],EAX; ADD EDI,4` with `STOSD`; the following ESI ADD reestablishes all relevant flags before the next access. Normal-exit and fault-context SMT queries are UNSAT. The full body ran in a private ROM with USE32 entry, separate segments, nonuniform source and canaries. Both variants separately preserve their 32 pixels, eight registers and EFLAGS.

The #PF fixture uses its own Ring0 pager with tables below 1 MB: CR2=82000h, CR3=68000h, error 2. Both 0939h faults preserve the same GPRs and EFLAGS; only the original/compact code selector differs. Complete recovery is checked separately for both variants. PUSHAD saves handler-entry ESP; add 16 bytes to reconstruct pre-fault ESP for this same-privilege #PF. This is not a Ring3 COW or Windows-handler test.

The first fixture with structures above 1 MB timed out and is retained as invalid instrumentation. The repeat removes the A20 dependency; the timeout is not attributed to Windows and its problematic PTE is not modified.

## Documented cycles and measurements

The 80386 execution table assumes decoded instructions: memory-to-register MOV: 4 + ADD: 2 versus LODS: 5; memory MOV2 + ADD: 2 versus STOS: 4. Theoretical execution savings are 1 for loading and 0 for storing, before prefixes, fetching and the memory system. Differences below are PIT measurements of the 86Box interpreter, 16 alternating AB/BA samples of 1000 calls. Positive values favor the alternative.

| CPU profile | LODS cycles saved | STOS cycles saved | Recipe 38 exact15 saved | Complete 32-pixel kernel saved |
|---|---:|---:|---:|---:|
| 386 | 1.01 | 5.97 | -1.01 | 191.99 |
| dx2 | -2.96 | 1.96 | -1.96 | 64.03 |
| dx4 | -3.02 | 1.93 | -2.01 | 64.03 |
| am5x86 | -3.02 | 2.01 | -1.90 | 63.92 |
| am5x86_160 | -3.08 | 2.01 | -2.01 | 63.96 |

On Am386 the complete kernel changes from 46175 to 40448 median ticks per sample: about 192 fewer cycles per call, approximately 6 per pixel. This is a full-harness difference with identical call/check overhead and an identically adapted RETF exit in both copies. It is neither physical-hardware measurement nor an installed-OS speedup. The revision with separately retained variant results preserves those medians.

References: [MOV](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm), [LODS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LODS.htm), [STOS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/STOS.htm), [XCHG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/XCHG.htm).

## Observers,609 bytes and integration

The expanded map includes observed copies from segments2,5 and19, separating code, data and the mutable generated object. Untraced copy shapes force whole-source-segment protection. Non-REP reads and unexecuted paths still need analysis; no nonexistent global closure is claimed.

Revalidation covers 63 regions/609 bytes in six 1394BUS/ACPI files. Three numeric matches were classified; no confirmed padding reference was found. These are not DIBENG bytes and cannot be pooled into its budget. Indirect-read closure remains pending: 0 bytes globally recertified, 0 reused.

Integration still requires: certification of all generator entries/observers, preservation of length and CPU-adjustment contracts, an independent native 486 path, generation-overhead measurement, and real Windows/Ring3 fault, concurrency and stability tests. An isolated proof does not bypass those requirements. R6e ISOs, strict disks and earlier revisions remain intact.

The 25,806 incomplete opcode callbacks are not automatically classified as Windows failures. The legacy exception log only recorded #PF at 14F9h, so it cannot identify the exception for every attempted pixel access. Post-opcode counting avoids weighting these attempts as completed instructions. Total and compact-prototype-only projections are published separately.

There were 4,635 copies from mutable object 19, at 0327:3065 and 0327:306A. Their addresses overlap ranges also used for generated code, but sharing an address is insufficient: 1,098 samples were zero and 580 matched the latest preceding generation snapshot prefix. The semantic roles of both consumers remain uncertified. No source/destination overlap within one linear base was observed. These findings do not close physical aliases or authorize changing observed bytes. A partial sample is not a full large-copy certificate.

[Complete generated analysis](recipe-superopt/generated-retired-analysis.json), [instruction-level execution map](recipe-superopt/generated-instruction-map.jsonl.gz), [all-segment copy observers](all-segment-copy-observers.json), [609-byte revalidation](reserved-609-revalidation.json), [template audit and ISO recovery](TEMPLATES-EN.md), [private constructor rebuild](template-constructor-rebuild-verification.json), [preservation hashes](preservation-verification-final.json).

Reproduce with `source/recipe_superopt.py` and `source/enrich_recipe_family.py`; build/profile with `build_generated_retired_observer.py`, `prepare_generated_retired.py` and `generated_retired_controls.py original-am386`; analyze with `analyze_generated_retired.py`. Every trial needs a new folder and unique ID; do not overwrite an earlier run. ROM scripts are `recipe_timing.py`, `recipe_whole_kernel_timing_r2.py` and `recipe_whole_kernel_fault_r3.py`. Measurements remain in private folders and SMT2 queries beside the catalogue.

## Generation and execution frequencies in the same trial

These counts come from one signed FE/Am386 run. Only complete copies whose bytes match the emitted object are included. A completed entry is the recipe’s first opcode, not proof that the whole recipe or function completed. Backedges can execute a recipe many times after generating it once.

| Recipe | Generation copies | Objects containing recipe | Completed entry opcodes |
|---|---:|---:|---:|
| 0 | 366 | 207 | 31056 |
| 2 | 2 | 2 | 32 |
| 4 | 119 | 119 | 9952 |
| 7 | 19 | 19 | 304 |
| 13 | 1 | 1 | 16 |
| 15 | 19 | 19 | 304 |
| 16 | 1 | 1 | 16 |
| 34 | 22 | 10 | 608 |
| 36 | 8 | 4 | 128 |

[JSON](recipe-superopt/retired-recipe-frequencies.json), [CSV](recipe-superopt/retired-recipe-frequencies.csv), [copy-epoch classification](generated-copy-epoch-classification.json).
