# Windows 9x R10e — progress report, round 1

UTC: 2026-12-07T00:05:12.859422+00:00

**R10e remains open. The first optimization is not yet admitted: 0 integrated. All three R6e ISOs, Strict references and frozen disks remain intact.**

In this report, “original” means this research’s prior reference, which retains earlier compatibility patches. It does not mean an unmodified Microsoft installation. Only new changes in this round are counted.

## 1. Were the DIBENG 09C3 obligations closed?

No. Existing Z3, fixup and entry proofs were reused. The CS:D36 reader was excluded by its D09..D89 range, and descriptors were checked in 105 real windows. Three contracts remain: code-reader/copy aliases; indirect/callback writer invariants for slots 57h/59h/5Dh; actual FE recovery applicability with moved memory-instruction PCs. No observed fault is not a proof of those contracts.

## 2. Was the 25-byte variant installed?

No. FE/SE and Me candidates remain staged. The tested loaded modules were original. There was no experimental integration or ISO promotion.

## 3. What performance did it produce inside Windows?

There is no measured Windows A/B gain. Two FE A/A runs completed twelve phases, 216 cursor movements and three valid windows. All 105 local windows match exactly: 48 multiplying entries and 57 bypass entries. Original local costs are 48/52 cycles on the negative route and 58/62 on the bypass route, depending on exit. Enclosing-function measurements match in 88/105 cases; 17 vary, ranging from −14,001 to 24,345 cycles. These are 86Box model counters inside Windows, not wall time or physical hardware measurements.

## 4. Was the observer bound to Me?

Yes, for the recorded finite workload. Installed KRNL386 fingerprints bound actual selectors 014F/0157 instead of assuming FE selectors 013F/0147. Captures include 576 objects, 307 distinct full-content hashes, 2,393,673 retired instructions, 25,902 aborted and 2,419,575 prefetched; accounting reconciles exactly. There are 3,547 copies and 1,196 recipe copies, zero fetch-byte mismatches and zero DIB5:00E5 bridge fingerprint failures. All 25,902 page faults returned to a retry without GPR or defined arithmetic-flags/DF differences. Legitimate VFLATD DS/ES base changes are distinguished from corruption. The 307 content hashes are not directly comparable with FE’s historical 177 normalized CFG forms.

## 5. Which VFLATD contracts were fully closed?

Only the existing bounded scope: ownership/identity of two objects extracted from installed FE VMM32 and reproduction of three retained paths of Windows’ original 64-KiB specialization. All callers, aliases, reentry, VMM failure paths, devices and sizes are not certified. The constructor’s 13 removed/15 inserted bytes are original Windows behavior, not patch savings. Me’s ordinary-RAM fault at CR2=80266840h is not automatically covered by FE’s banked-memory proof.

## 6. Was a DF=0 transformation admitted?

No. At most three existing sites were ranked: P5 object 298:0979 (236 starts, DIB5:3376 emitter), P3 object 184:0972 (128; recipes 90D0/948E), and P1 object 85:097A (128; emitter still unbound). Each could save five bytes if admitted. Existing local proofs and 110 recorded-CFG DF=0/direct-entry results were retained without repetition. Publication, later aliases, indirect entries, observers, banked recovery and cost/amortization remain open.

## 7. Was a generator optimization integrated?

No. The new Me binding is observation instrumentation. Templates, recipes and generated blocks were not changed. Object 19’s global lifetime/aliasing guarantees remain open.

## 8. Did Me work with Explorer and Cirrus?

Partially validated. With Explorer as shell, desktop, icons and taskbar were observed at 640×480×8; Notepad with text, Minesweeper, window movement/scroll/repaint, cursor and storage were exercised. Start was visually confirmed in Explorer2/boot1 and Explorer3. Explorer3 bound exactly R10EU4, its three items and three persisted files, with zero native diagnostic errors. However, its screenshot has a white content pane: painted file icons/names and prolonged stability are not validated.

## 9. Were shutdown, reboot and persistence verified?

Yes, within finite tests. Explorer1 and Explorer2 each performed two boots using ExitWindowsEx(EWX_REBOOT), without host reset; they verified all 16,384 uniquely signed bytes after reboot and ended in native shutdown. Explorer3 and FE-DX1 also shut down natively. The safe-to-power-off frame must match a previously inspected reference before 86Box quits. No VM from this round remains active.

## 10. What DirectX is available in FE and Me?

FE has DDRAW/DSOUND/DINPUT 4.5.1.1998. Me has DDRAW 4.7.0.700 and DSOUND/DINPUT 4.7.1.3000. Capability is not inferred from version numbers: DirectDrawCreate returned S_OK for default/hardware/emulation; QueryInterface for the actual IDirectDraw4 IID returned E_NOINTERFACE (80004002h) in FE and S_OK in Me. Each system completed 24 system-memory blits, verified 6,456 pixels with zero differing bytes and 256 palette entries. Not all requested surface combinations were supported. DirectInput 0500h and keyboard device/capabilities worked. DirectSoundCreate returned E_FAIL (80004005h) with sound disabled; audio remains unvalidated and sole causality is not proven. Me Explorer2 demonstrated contrasting primary-surface fills at one sampled pixel; this is not FPS or a whole-presentation oracle.

## 11. Was Street Chaves executed?

Not in these Win9x tests. All 355 local files (50,116,403 bytes) were verified, and the IDirectDraw4 gate associated with “Necessary since DirectX 6” was identified from separate NT4 analysis. The same native IID probe fails in FE and works in Me. This favors investigating Me but does not establish game launch, gameplay, audio, FPS or compatibility. No capabilities were falsified and the game was not modified.

## 12. What independent optimizations were identified?

No new independent Windows optimization was admitted. Host storage scanning now caches cluster geometry per volume; allocation equality was checked on six real files, while live free-space queries and limits remain unchanged. No Windows saving is attributed to it. Future handler-trace export was also corrected without changing the Me9-used controller or rerunning the VM. XP’s #UD dispatcher and contracts were not imported.

## 13. How many changes were actually integrated?

Zero new Windows binary optimizations; zero ISO changes; zero eliminated trampolines, reintegrated helpers or reused certified persistent bytes. Private diagnostic EXEs, native observers and shell/autostart configuration were prepared. Original CPU routes remain because the candidate was not installed. Prior Cirrus repair and instrumentation are not counted as optimization patches.

## 14. How much additional storage was consumed?

Exact initial/final space, growth, observed maximum and largest-file figures are given below and in FINAL-STORAGE.json. Only one current private raw image per system is retained, with compressed 64-KiB checkpoints and CAS. No ISO, historical disk, new media or QEMU machine was created. The large global free-space increase comes from other projects and is not attributed to this round’s cleanup.

## Candidate bytes and obligations

| Site | Original | Staged alternative |
|---|---|---|
| DIBENG1:09C1 | `EB 07` → 09CA | `EB 05` → 09C8 |
| DIBENG1:09C3..09DB | `F7D86BC00603F080C2228B876E003E8B8E68002BC1B5307C11` | `6BC0FA03F080C2228B876E003E8B8E68002BC1B5300F8C1100` |
| MOV AX,DS:[BX+6E] | 09CD | 09CB |
| MOV CX,DS:[BP+68] | 09D1 | 09CF |
| JL | 09DA: `7C11` | 09D8: `0F8C1100` |
| exits | 09DC / 09ED | 09DC / 09ED |


The NEG AX + IMUL AX,AX,6 → IMUL AX,AX,−6 fusion preserves the modulo-2^16 relation. Existing offline proofs check final registers/flags and both modeled operand-fault contexts. Two arithmetic bytes are reused by the Jcc: no free bytes, added NOPs, helpers or growth remain. Original TF/#DB boundaries are not reproduced; Performance accepts this debugging difference, not functional recovery differences. The historical same-CS-page claim is now explicitly limited to 105 observed contexts, not every possible loader layout.

## Costs: manual, ROM and guest

The 80386 manual gives 13→11 cycles for NEG/IMUL/ADD arithmetic; this is theory, not a physical Am386 measurement. The inspected interpreter declares 14 cycles for this register IMUL form. USE16 PIT ROMs with identical caller/address and A/A+ABBA controls give approximately +2 saved cycles on Am386 and +1 on DX2 for the negative route, both exits. Bypass entry: DX2 shows zero difference on both exits; taken Am386 is approximately zero. Not-taken Am386: A/A zero, u1 zero, u4 −0.491071 and u16 −0.126860 cycles/operation, scaling like approximately two cycles per outer loop. This is retained as a bounded observed regression, neither dismissed as noise nor extrapolated to Windows. No fresh DX4/Am5x86 timings were made this round. Prior compact ×−6 and fast ADD+LEA variants remain Pareto candidates.

## Frequencies, faults and negative results

Me8 phases 7/8 explain 1,002/1,126 Cirrus-site executions (~89%): Notepad/scroll and Minesweeper concentrate BITBLT, REALIZEOBJECT and OUTPUT. This covers instrumented sites, not the full driver; 09C3=0 in that workload does not prove unreachability. Me9 distinguishes page-fault errors 4:12,842, 5:12,843, 6:145 and 7:72. Origin/return events were retained, but 29/29/723/29 handler-instruction payloads were not exported; their availability is not claimed. run_me_binding_v2.py prepares bounded export for future tests. Regressions cover 0/1/65/129 rows, gzip, 64-DWORD shape and missing-row rejection; these are synthetic transport tests, not Windows tests.

Explorer1 received an unplanned Win+R sequence during phase 3; it is retained as a confound, with no performance claim. Explorer2 incorrectly counted the WINDOWS window (219 items) as the test folder on boot1; boot2 counted three but lacked caption binding. Those folder-identity claims are invalidated. Its menu detector produced one native diagnostic error per boot, retained unchanged: boot1’s image shows Start, boot2’s does not. A premature boot2 certificate was marked `.invalid-assumption.json` and replaced by the correct observation. Explorer3 fixes identity and confirms Start but retains the white content-painting issue as unresolved.

## Preservation, reproduction and next step

Preservation audit verified 15 protected files, two Strict streams and two frozen disks. Originals, negative results and checkpoints remain. Only one VM and one TCP controller per trial; all windows were hidden. Archived WinPOPBit/QEMU projects were not reopened or changed. Cirrus configuration remains specific to GD5422 ISA/640×480×8, not a universal fix.

Current FE disk: `windows/fe-r10e-dx1/disk.img`, closed, diagnostic shell. Current Me: `windows/me-explorer-3/disk.img`, closed, Explorer plus autostart diagnostic. Do not boot a completed run identity again: prepare a new UID. Previous INIs are retained as `.before.zlib` per case. Me8 and prior states are logical 64-KiB checkpoints; read with `source/checkpoint_view.py` without reconstructing full disks. `checkpoint_final.py` verified byte-for-byte reconstruction and retained both current raw files. Do not run ISO builders: the candidate is not admitted. Offline recipes retain originals+hashes, `prove_compact_block.py`, `audit_compact_block_entries.py` and `build_compact_staging.py`; regenerating staging does not authorize integration.

The next 09C3 decision depends on three region-specific contracts, not VFLATD’s global contract. Contexts of the three local copy consumers (06E6 ES:SI, 0932 FS:ESI, 0D4B FS:SI) are retained; lacking CS overrides does not exclude aliases. If these cannot be closed, keep the candidate blocked and continue one of the three ranked DF=0 sites without expanding the catalogue. File browsing needs a delayed-paint/control-visibility test. Street Chaves still needs an actual game trial and audio environment. SE retains staging and its ISO, with no new installation or functional validation.

## Primary evidence

- [DIBENG admission](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/DIBENG-admission-obligations.json)
- [Local consumers](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/DIBENG-local-consumer-contexts.json)
- [FE A/A](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FE-AA-measurement.json)
- [Me generated observer](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me-generated-code-validation.json)
- [Me hot routes](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me8-hot-routes.json)
- [DF=0 priorities](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/three-DF0-priorities.json)
- [Exact folder](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/Me-exact-folder-validation.json)
- [FE DirectX](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FE-native-DirectX-validation.json)
- [Installed DirectX files](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/installed-DirectX-components.json)
- [Street files](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/StreetChaves-local-verification.json)
- [Future handler export](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/handler-export-revision.json)
- [Handler export regression](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/handler-export-regression.json)
- [Me Explorer1](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-explorer-1/native-analysis.json)
- [Me Explorer2](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-explorer-2/native-analysis.json)
- [Protected references](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/reference-preservation.json)

## Measured storage

| Metric | Bytes |
|---|---:|
| SSD free, round initial | 149,882,834,944 |
| SSD free, final sample | 377,310,007,296 |
| R10e initial allocation | 32,768 |
| R10e round initial allocation | 1,106,280,448 |
| R10e final allocation | 1,250,754,560 |
| Round net growth | 144,474,112 |
| R10e net growth | 1,250,721,792 |
| Maximum observed R10e allocation | 1,250,754,560 |

The two current raw images were reused (~511 and ~510 MB allocated). The largest new files this round are two ~56.16-MB observer executables, followed by ~2.10-MB object metadata, ~1.61-MB buffer contracts, ~1.56-MB compressed page-fault records and ~0.45–1.53-MB deltas. They are not duplicated in a ZIP. The final sample precedes only these small appendices; the maximum is observed, not continuous telemetry.

[Exact storage record](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/integration-round1/FINAL-STORAGE.json)
