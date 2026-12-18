# Windows9x R10e — ronda2 en curso

Cola: `integration-round2/RESEARCH-QUEUE.json`; estado: `integration-round2/CURRENT-STATE.json`.

Una VM oculta activa: Me7, controlCx486DLC40; controlador `integration-round2/source/run_cx486_application.py`, sesión1117. No abrir segundoTCP. Imágenesprivadas actuales: `windows/me-apps-7/disk.img` y `windows/fe-appdata-4/disk.img` (datos, noFEboot). Me6 terminó por un fallo del instrumental ante una lecturanomapeada, no por unfallodeWindows. Estadosanteriores preservados como deltas verificados, no marcadoslimpios.

Cerooptimizacionesnuevas deWindows integradas; ISOintactas. Informesbilingüesprovisionales en `integration-round2/ROUND-REPORT-ES.md` y `ROUND-REPORT-EN.md`; su secciónMe6aún debeactualizarse con el controlMe7 y el defecto delinstrumental.

## R10e round 2 latest checkpoint

UTC 2026-12-08T21:59:09.901808+00:00. Me9 booting privately, controller session88838, UID 28ffbfc002255206c5ab3a71abba01c7. Current RAW pair: windows/me-apps-9/disk.img and windows/fe-appdata-6/disk.img. Previous Me8 interrupted with unknown cause; exact checkpoints preserved. Original game payload355/355 verified. Native IDirectDraw4 and DirectSoundCreate were qualified in Me8;67buffer creations recorded but audio playback/menu/gameplay still not confirmed. R5 observes sound methods from launch and supports ordinary guest mouse activation plus bounded audio-level reads. No Windows optimizations or ISO modifications. See integration-round2/CURRENT-STATE.json and INTERRUPTIONS.md.


## Me9 validation checkpoint 2026-12-08T22:14:24.263705+00:00

Read updated project AGENTS.md. Me9 private Cx486DLC control, controller session88838/UID28ffbfc002255206c5ab3a71abba01c7; one VM, one TCP. Phases1/2/3 passed, actual helper IID4 and originalgame IID4 fingerprint-qualified; wavecaps and PCM format query return0. Native GDI loading calls observed returningTRUE. Menu, gameplay and audio output remain unconfirmed. Host muted; bounded audio ring tap proven pre-gain against pinned link objects. Existing private RAWs only; previous interruptedMe8 preserved by exact deltas; ISO/frozen refs untouched. See integration-round2/Me9-validation-checkpoint.json and CURRENT-STATE.json.


## Me9 checkpoint 02 2026-12-08T22:31:38.026470+00:00

See integration-round2/Me9-validation-checkpoint-02.json. Native original game initialization progressed through78animation paths and into effects; unchanged finalRET marker at0049DF1D armed after fingerprint-qualified original gameIID4. No confirmedmenu/gameplay/audio yet. Same controller88838, currentUID28ffbfc002255206c5ab3a71abba01c7. Native hostPID13148 differs from temporary analysis tool-session numbers. ISO/frozen references untouched; previous checkpoints retained.


## Me9 checkpoint03 2026-12-08T22:55:16.475253+00:00

Original FormCreate returned492321emums;99buffers/98Lock/Unlock allS_OK, new native vtables certified. Full VCL/DelphiX startup remains under observation; black client and continued small-bitmap conversions. Click+5emusec did not showmenu. No Play/PCM/menu/gameplay claim. See integration-round2/CHAVES-VALIDATION-ES.md and checkpoint03. ISO/frozen refs unchanged.


## Me9 checkpoint04 2026-12-08T23:15:43.058921+00:00

Distinct finite loading loops positively observed via pending-call live stack:78-item loop at553600ms,then75-item loop at713600ms. Latest index50/remain25. Same controller88838 now bounded-loading span b1093876cfe14537, automatic early hold on lifecycle/audio/dialog. Pending exportfa1d23c7c6f567ed. No menu/gameplay/PCM yet. See integration-round2/CURRENT-STATE.json and checkpoint04; no second connection/VM, ISO unchanged.


## Me9 checkpoint05 2026-12-08T23:24:12.392369+00:00

Original video-selection menu visually confirmed; nativeZ400×300 choice responded with original intro. Game timer positive at728230ms. Main title/fight/Play/nativePCM pending. Same offscreen controlCx486DLC40/session88838. Active20second batch33bbd2c5048a518a, nextAPIa9097690e171bbcb. See integration-round2/checkpoint05 and CURRENT-STATE.json. No ISO/guest code patch.


## Me9 checkpoint06 2026-12-08T23:57:36.751923+00:00

Main title,selector,Chaves choice confirmed.Native coin PCM captured and correlated with qualifiedS_OK gamePlay.C01fighter sheet loading; combat still pending.Same Cx486DLC/offscreen/controller88838.Active bounded span7e8a3579121a6996,exportf77bf0dd4b042a87.22historicalAPI exports archived losslessly;restore instructions in integration-round2/API-HISTORY-RESTORE.md.R6helper compiled only,not installed.ISO/ref binaries untouched.See checkpoint06 and CURRENT-STATE.json.


R2 2026-12-09T00:28:35.413607+00:00: Me9 original Chaves menu/selector/active fight and native PCM positive on Cx486DLC40 control. User controls and clean shutdown pending. See integration-round2/Me9-validation-checkpoint-07.json. One existing VM/controller88838; ISO unchanged. Updated AGENTS.md read.

R2 2026-12-09T00:40:50.014100+00:00: Me9 player jump and strong kick/block positive. Normal close raised qualified original List index out of bounds(1); cleanup still progresses. No clean exit claim. Checkpoint08 retains evidence and archive index.


2026-12-09T00:56:16.586999+00:00 — Me9 control closed: menu/selector/active fight/player jump-kick/block and native PCM positive. Native Display Settings:Cirrus640x480256colors. Game exit0, native OS safe shutdown; original List index out of bounds(1) close dialog retained. Both disk deltas verify exact reconstruction. See integration-round2/Me9-validation-checkpoint-09-final.json. No active VM/controller. Next: fresh R6 Am386 comparison by private-pair reuse, no new full RAW/ISO.

2026-12-09T01:04:14.603180+00:00 — Me10/R6 Am386DX40 comparison launched once offscreen, session26623, UID422b1d819165bca5d22f0be982f1cd73. Me9 clean native shutdown and exact deltas preserved (close error retained). Existing RAW pair renamed/reused as me-apps-10/data7; no new full images or ISO edits. Native gates pending.

2026-12-09T01:18:27.728938+00:00 — Me10 Am386 native desktop, fresh GetDeviceCaps640x480x8 and actual helper/game IID4 S_OK qualified. Fresh game identityFS8159594C/CR359f000. Original loading span d237a9f862aef916; menu/fight/PCM pending. Checkpoint integration-round2/Me10-validation-checkpoint-01.json. One controller26623; ISO unchanged.

2026-12-09T01:40:06.489812+00:00 — Me10 native assets:78 animations/effect86, no menu yet. Active bounded span6998de519279b06f, API11d42f5121cdc7fa after span. Me9 retained-object ledger reconciled with explicit2383drops; P5 existing family439store starts, no admission. Checkpoint02. OneVM/controller26623; ISO unchanged.

2026-12-09T02:01:39.647113+00:00 — Me10 checkpoint03: originalFormCreate RET699896;1nativeDSound/99buffers/98LockUnlock S_OK;freshGame-context DSND/DSBF+8method slots qualified. Original initialization graphics still processing;menu/fight/PCM pending. Active span8dc22bee78ed9f3f/API8313014f7d30b12a; onecontroller26623. NativeEsc exit plan documented, not runtime-tested. No ISO changes or new Windows optimizations.

2026-12-09T02:21:42.181142+00:00 — Me10 checkpoint04: original Am386 video menu and intro confirmed,400x300windowed selected. NativeTimer/GameMessage-loop fingerprints positive, native Cirrus/DIBENG calls captured at menu. Fight/PCM still pending. Intro waitc0615262496d760e via sole controller26623. ISO unchanged.

2026-12-09T02:28:17.495160+00:00 — Me10 checkpoint05: Am386 menu/intro/complete Chaves selector and nativecoinPCM confirmed. Actual game Play S_OK within1s capture,14436nonzero stereo samples. Chaves confirmation d8a0c1cb5270d45b; fight still pending. Onecontroller26623; ISO unchanged.

2026-12-09T02:46:15.820251+00:00 — Me10 checkpoint06: actualAm386 Chaves/Quico battle/HUD and loopmusicPCM positive. Fullbars/VEM start reached. PlayerUp8 testfbcf61fda2dec7f4 pending; no fullround/normalexit claim. Onecontroller26623; ISO unchanged.


## 2026-12-09T02:57:15.669583+00:00 — Me10 checkpoint07
Am386 menu, selector, jump, live combat and native PCM confirmed. No full round or player attack claim. Original Esc requested via the single controller26623; cleanup and native shutdown pending. Updated global/project AGENTS read without duplicate experiments. ISO unchanged.


## 2026-12-09T03:05:41.213547+00:00 — Me10/Am386 closed
Menu, selector, live combat, Up jump and native coin/music PCM confirmed. No full round/player-attack/FPS claim. Original Esc exit0, helpererrors0, no observed close dialog and native Windows shutdown verified. Single controller26623 and VM closed. Both current disks have byte-exact closed delta checkpoints. ISO/protected-reference audit passed. See integration-round2/Me10-validation-checkpoint-08-final.json and Me10-CONTROL-VALIDATION-ES.md. R10e remains incomplete; open contracts and observer design are in CURRENT-STATE.json/RESEARCH-QUEUE.json.


## 2026-12-09T23:38:50.250768+00:00 — Me11 internal FPS measurement
User requested native Street Chaves counter on Am38640. Reused exact-checkpointed Me10/data7 RAW pair by move to Me11/data8; fresh helper UID b6c909e32ffb44c78c293b3b318f5d7a, same Windows/game/ISO. Original controller unsupported ml off at0ms preserved; corrected controller52234 attaches to same offscreenVM21536 with no restart. Automatic boot/native phases/initialization underway; no FPS samples admitted yet. See integration-round2/Me11-checkpoint-01-prepared-and-booting.json and Me11-counter-static-contract.json.


## 2026-12-09T23:50:38.467741+00:00 — Me11 controller recovery02
R2 observer entry path was gated by w9f_enabled0. Pre-enablement zero records are invalid negatives, not Windows failures. Stopped only verified own Python controller23352; retained VM21536. Controller60645/source run_application_r7_fps_r3.py attached, enabled documented ml on, verified same native ready8 mailbox, unchanged hardreset1/soft0 at228000ms. Completed native phases were not replayed and Chaves was not relaunched. First timer/measurement still pending.


## 2026-12-10T00:23:55.785001+00:00 — Me11 checkpoint03
Observer positive: original FormCreate RET boundary at668512ms, sameVM/controller60645, no reset. Game initialization continues to first timer/menu. Independently reconstructed94 exact old Me10 counter windows from original stack ABI: unrounded0.71368374699/s,131711native ms; actual old integer field was not captured. These are retrospective old-run data, not new Me11 samples. New integer/combat measurement remains pending.


## 2026-12-10T00:54:17.575160+00:00 — Me11 menu and opponent
First original Timer1104872ms, native400x300video menu and Chaves selector confirmed. This run drew opponentBruxa do71, not oldMe10Quico. Requestfdca2430f91e43c7 advances120native seconds of loading; sameVM21536/controller60645. ActualFPS counter not armed yet. Use analyzerR2 (original pinned analyzer wrongly assumed rawDS.limit is always an expand-up upper bound; actual Ring3 code accesses beyond that value, access-type must not be assumed). Native producer/commit,base0, paging rights, callback/owner, VMT and FS/CR3 remain required. No guest instruction/segment changes.


## 2026-12-10T01:17:34.832231+00:00 — Me11 FPS complete
Native integer counter[1]; unrounded same-counter rate0.710003/s over9 committed combat windows. Original Esc exit0/helpererrors0/native OS shutdown verified. OneVM/controller closed, exact disk checkpoints retained, protected references/ISOs pass. See integration-round2/Me11-FPS-ES.md. R10e optimization contracts remain open.
