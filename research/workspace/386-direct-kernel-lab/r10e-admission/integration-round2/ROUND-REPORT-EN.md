# Windows 9x R10e — round2, work-in-progress report

UTC: 2026-12-09T03:05:41.213547+00:00

The round continues. Pending native results are neither negative findings nor approvals. ISOs remain intact.

## 1. DIBENG contracts

None of the three complete contracts is closed. Conditional CS:DA7/DCB reader bounds, the existing CS:D36 exclusion and105 windows are retained. Every4096 CS-base residue gives the same code-page set, without assuming alignment. Actual GlobalAlloc/Free/Wire/Unwire/Fix imports were resolved. External FS-pointer aliases, all legal57h/59h/5Dh writers/callbacks, and real FE recovery at shifted PCs remain open. No universal VFLATD prerequisite was imposed.

## 2. 25-byte variant

Not admitted or installed. NEG/IMUL6/ADD shrinks7to5bytes using IMUL−6/ADD; the2bytes widen JL. EB07→EB05 at09C1; reads09CD/09D1→09CB/09CF; JL09DA→09D8; exits09DC/09ED unchanged. No growth, NOP or persistent free bytes. Compact and fast Pareto variants are retained.

## 3. DIBENG net benefit

Original FE frequencies are48 multiply entries and57 bypasses:33 final branches not taken and24 taken. Assuming the retained2-cycle ROM multiply saving and including the bypass regression gives conditional workload projections of96cycles(u1),79.7946(u4),91.8136(u16). These are not Windows A/B measurements. The u4/u16 regression scales approximately as2cycles per outer loop; it is retained and its cause is unproved.

## 4. P5, P3 and P1

No complete transformation is certified. P5:52retained copies linked to3emitter/table formats; removed flags die in52/52 scoped CFGs, but21uses need fault composition. P3: new Z3 proof of full registers, memory and defined flags at the second DS-read boundary under DF=0 and ordinary RAM; undefined AF/OF excluded, DF=1 counterexample retained. P1: partial link to DIB5:B58D in the B54C/74-byte template, emitter4B07 with CS override and length atB596;64captured bytes and74static bytes match the final snapshot. Last10copy-time source bytes are missing. P5 now has19conditional format-dispatch targets and12writers for the three pending frame fields. All four3376/7descriptors are linked to ordinary/special-format branches; the latter were not proved486-only. Publication, lifetime, global preconditions, observers and banked recovery remain open.

## 5. Generation and amortization

Five real-USE32 PIT profiles completed. P5 saves≈8cycles/execution on Am38640 and loses≈1 on DX2,DX4 and both Am5x86 profiles. The USE32/address16 REP MOVSB7→2-byte microcopy saves≈20/15cycles respectively. This is not full-generator cost or a standalone same-output proof. Conditional local budget: N·execution_saving+copy_saving−generator_overhead. At236starts this gives≈1909cycles on386 before unknown overhead; no actual Windows break-even is declared. Native486 code is retained.

## 6. White Explorer painting

Resolved in the finite Me4/Am386 test: after30.529additional seconds of ordinary processing, all three ONE/THREE/TWO icons/names, toolbar and task pane appeared. Explicit redraw happened later as a separate control. Initial64CLR_INVALID values were invalid samples, not black pixels. No DLL change was needed and universal stability is not claimed.

## 7. Audio with an active device

Me10/Am386 confirms native coin and battle-music PCM without synthesis or physical host playback; qualified Play S_OK, RMS −41.62/−29.75 dBFS.

## 8. Actual game IDirectDraw4

Helper and original Chaves obtained their actual IDirectDraw4 IID with S_OK/non-null pointers; fingerprints and unchanged payload are retained.

## 9. Actual gameplay

The initial white/black window was transient in this run. The unchanged original game completed initialization and image conversion, displayed its menu and responded to controls. Original FormCreate returned at 699896 emulated ms; the first observed timer entry was at 1130771 ms and the menu was captured at 1133701 ms. These are instrumented-run timestamps, not a startup benchmark or proof that every delay has the same cause. Video menu, introduction, full Chaves character selector and actual Chaves/Quico combat were confirmed, including stage, HUD, collisions and timer progression 90→87. Up after VEM produced a visible player jump. V and C were sent, but no unambiguous player attack animation is certified. No full round or match was completed. Original Esc returned to the desktop by 1722895 emulated ms. Native GetExitCodeProcess reported 0; the helper recorded zero errors. No close-time MessageBox was observed and the API ledger dropped no records. The watch armed before Esc observed no FormClose entries and 99 sound-list getter entries. The original Me9/Cx486DLC Alt+F4 List index out of bounds (1) error remains preserved. Esc follows a different original path, consistent with static analysis; this is not a universal game fix. Native Windows shutdown was verified, then the sole controller and VM closed normally, without End Task, reset or forced termination.

## 10. New graphics paths

Me4 supplied596objects with reconciled accounting:1,209,185retired,149aborted,0partial REP and1,209,334prefetches;0byte/fingerprint mismatches. Initial543objects without retirement were quarantined;26PFreturns without retry telemetry are not Windows failures. The later149returned and retried without GPR/ARDF differences. Existing P5 has192qualified starts in Explorer/UI, not the game. Me7/Cx486DLC adds2048fully reconciled retained objects,151hashes,4,611,837retired and47aborted instructions; all47faults returned with observed retries. There were885objects dropped by saturation and zero P5 starts in the retained subset: neither global absence nor game evidence. This is not universal coverage.

## 11. General opportunities from the game

Am386 menu, combat, jump, PCM, Esc exit0 and native shutdown confirmed. No full round or FPS measurement. 2048 retained/503 dropped objects; scoped counts in Me10-instrument-scope-reconciliation.json. No newly admitted optimization.

## 12. Integrated modifications

Zero new Windows optimizations, reintegrations or ISO changes. Original game preserved; final15-file/2-Strict-stream/2-frozen-disk audit passed.

## 13. Storage

Cumulative R10e storage: initial SSD free 83553894400 bytes, final sampled 373451468800, minimum sampled 60989517824. Current project growth 1863667712 bytes; peak sampled growth 1898905600. Largest files are the reused RAW pair followed by observer executables; paths/sizes are in STORAGE-CURRENT.json. Shared free-space changes from other projects are not attributed to this research.

## PIT / 86Box

| CPU | P5 cycles saved/op u16 | REP cycles saved/copy u16 |
|---|---:|---:|
| 386 | 8.004463 | 19.998881 |
| dx2 | -0.995784 | 15.004958 |
| dx4 | -1.002604 | 14.998138 |
| am5x86 | -1.009424 | 15.004958 |
| am5x86_160 | -1.014881 | 14.994045 |

Model measurements; neither Intel timings nor Windows performance are inferred.

## Trial integrity

Me5 result metadata was mistakenly written to the previous FEdata1 volume record. The misrouted record was retained and the historical association explicitly reconstructed from Me4; exact original bytes of that small record could not be recovered. Disk/checkpoint bytes were unaffected. The new controller derives the destination from preparation.json and refuses existing results.

Automatic review rejected a planned hardlink because writable evidence could be shared. A small independent verified copy replaced it; no approval remains pending.

