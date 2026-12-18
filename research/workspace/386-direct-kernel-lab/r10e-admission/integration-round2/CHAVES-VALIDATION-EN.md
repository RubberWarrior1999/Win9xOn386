# Chaves on Windows Me and Am386: closed validation

UTC: 2026-12-09T03:05:41.213547+00:00

The initial white/black window was transient in this run. The unchanged original game completed initialization and image conversion, displayed its menu and responded to controls. Original FormCreate returned at 699896 emulated ms; the first observed timer entry was at 1130771 ms and the menu was captured at 1133701 ms. These are instrumented-run timestamps, not a startup benchmark or proof that every delay has the same cause.

Video menu, introduction, full Chaves character selector and actual Chaves/Quico combat were confirmed, including stage, HUD, collisions and timer progression 90→87. Up after VEM produced a visible player jump. V and C were sent, but no unambiguous player attack animation is certified. No full round or match was completed.

Hardware: Am386 DX-40, 32 MB, ASUS ISA-386C, Cirrus GD5422 ISA and SB16 PnP. Native GetDeviceCaps reported 640×480, 8 bits per pixel and one plane before and after the game; this was not sampled during combat. The game used a 400×300 window. Helper and game obtained their actual IDirectDraw4 IID with S_OK and nonnull pointers, with qualified provider and caller fingerprints.

Native game audio is confirmed: unmodified 48 kHz stereo PCM for coin and battle music, 48000 frames each, with 14436 and 94550 nonzero samples. RMS was −41.62 and −29.75 dBFS respectively. Qualified Play and loop-music calls returned S_OK. Capture precedes the muted host gain, without synthesis or normalization. Physical speaker output is not claimed.

Original Esc returned to the desktop by 1722895 emulated ms. Native GetExitCodeProcess reported 0; the helper recorded zero errors. No close-time MessageBox was observed and the API ledger dropped no records. The watch armed before Esc observed no FormClose entries and 99 sound-list getter entries. The original Me9/Cx486DLC Alt+F4 List index out of bounds (1) error remains preserved. Esc follows a different original path, consistent with static analysis; this is not a universal game fix. Native Windows shutdown was verified, then the sole controller and VM closed normally, without End Task, reset or forced termination.

Game FPS was not measured; Quake was not tested on the same setup. 86Box frames and timer callbacks are not completed game frames. Original code contains an FPS= display reading DXTimer1+28h, but its runtime value and producer semantics were not captured. No FPS is inferred from the combat clock. See Me10-FPS-evidence-scope.json.

The qualified interval from menu to early combat added 659 CIRRUS 1:048E entries, 661 CIRRUS 1:0023 entries and 12835 DIBENG 3:2194 entries. It includes selection/loading and is not gameplay-only, FPS or proof of whole-function completion. All 2048 retained generated objects reconcile 47036049 retired instructions and 1107 aborted instructions; all 1107 retained page-fault records show return and retry. 503 objects were dropped. The existing P5 family has 585 sites and 701 retired store starts; these are not new candidates or admitted optimizations. Generation/execution frequency and coverage limits remain separate.

Me9 and Me10 are functional comparisons: disk state advanced and R6 adds telemetry. This is not an identical-initial-image performance A/B, and no Windows speedup is measured. Zero new Windows optimizations or ISO changes were integrated. The final read-only audit verified 15 protected files, two Strict streams and two frozen disks. Complete P5/P1/P3/DIBENG contracts remain open.

The current private disks have 64 KiB exact deltas with full byte-by-byte reconstruction verification: Me10 5625704776730ef51752a09d483657889f4487150afcd59ba04481f517a24054 and data7 6aff2c19a65afb52bc2915d47187626566ed4df23be9c6c8cb61f783cea022b2. The second disk was a data volume inside Me, not an FE boot validation. Closed certificates pin exact bases and pack hashes. No additional full RAW pair or historical ISO/disk was regenerated. Fourteen historical API exports occupy 2563233 compressed bytes versus 74140290 original bytes, losslessly verified; the final index and recipe restore individual evidence.

Cumulative R10e storage: initial SSD free 83553894400 bytes, final sampled 373451468800, minimum sampled 60989517824. Current project growth 1863667712 bytes; peak sampled growth 1898905600. Largest files are the reused RAW pair followed by observer executables; paths/sizes are in STORAGE-CURRENT.json. Shared free-space changes from other projects are not attributed to this research.

Evidence: Me10-validation-checkpoint-08-final.json, Me10-functional-validation-scope.json, Me10-final-native-journal.json, Me10-qualified-driver-interval.json and the PCM reports. Prior documents remain hash-addressed in document-history/*.zlib; closed Me9 certificates are unchanged. All tests ran without visible windows. Updated global/project instructions were read without duplicate experiments.


New Me11/Am386 native reading complete: integer FPS field1 and unrounded rate0.710003/s over9combat windows versusBruxa do71. This is TDXTimer, not an independent present measurement. Esc exited0,native Windows shutdown passed andISOs remain unchanged. Report: Me11-FPS-EN.md. Retrospective Me10/Quico0.713684/s remains separate.
