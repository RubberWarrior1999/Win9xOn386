# Windows Me: Cirrus 8bpp, twelve phases and native shutdown

Finite offscreen validation passed on the emulated Am386 DX-40,32 MiB,Cirrus GD5422 ISA,640×480×8. Seven private boots in this continuation: Me2,Me3,Me4,Me5-Cx486DLC control,Me6 configuration,Me7 functional run andMe8 confirmation. No installationISO was mounted or modified.

The native device problem is0. Both status and BOOT_LOG_CONF queries succeed; the resource handle is released. Live code fingerprints qualify Cirrus execution. All twelve phases complete with enabled non-overflowing counters and zero API errors. All49 reference cases match;80 surfaces compare655360 BGR pixels exactly with zero mismatches. Comparator controls are0,1,0,0/status1. Native ExitWindowsEx shutdown reaches the independently certified safe-to-power-off frame before emulator quit.

| Phase | Nominal operations | API errors | Cirrus sites | DIBENG sites |
|---:|---:|---:|---:|---:|
| 1 | 60 | 0 | 41 | 20 |
| 2 | 8 | 0 | 1 | 0 |
| 3 | 8 | 0 | 1 | 0 |
| 4 | 106 | 0 | 1 | 147 |
| 5 | 12 | 0 | 13 | 0 |
| 6 | 60 | 0 | 1 | 0 |
| 7 | 20 | 0 | 824 | 137 |
| 8 | 12 | 0 | 178 | 92 |
| 9 | 49 | 0 | 1 | 86 |
| 10 | 9 | 0 | 1 | 6 |
| 11 | 16 | 0 | 17 | 32 |
| 12 | 6 | 0 | 47 | 6 |

Counts cover the instrumented retired sites, not the entire modules. No Windows optimization or performance gain is claimed. This finite BENCH.EXE-shell workload includes Notepad and Minesweeper; it does not certify prolonged stability or every application/video mode.

## Configuration repair

INF persistence alone did not activate the adapter. The privateINI lacked the PnP selector and full VDD list; restoring display.drv=pnpdrvr.drv and display=*vdd,*vflatd did not by itself resolve native problem23. The Cx486DLC control reproduced the same0x08000621/status23 asAm386.

Live registry hierarchy comparison found missing ISA BootConfig and font profile defaults. Me6 restored100 REG_BINARY bytes from the validated identical FE hardware configuration through native registry APIs, preserving its4.10 serialization, plus three standard VGA font names. Me accepted the boot resource configuration after reboot and independently started the device. No PTE, problem flag or Windows executable byte was patched. BootConfig and fonts were restored together; their individual necessity was not isolated. This is a configuration-specific recipe, not a universal driver configuration.

Primary historical documentation: [Microsoft KB125174](https://mskb.pkisolutions.com/kb/125174), [KB273738](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/273/738.HTM), [KB140441](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/140/441.HTM).

## Instrument corrections

Me7 already passed functional graphics. A late pre-phase controller handoff was rejected after all phases had completed; the original error and independent reconciliation remain intact. Its per-phase frequencies are invalid because reset disabled collection. Me8 explicitly re-enables and checks collection and repeats the entire validation. Late handoffs now fail before touching the runningVM. Shutdown recognition compares an exact retainedPNG with a visually certified native frame after an explicit native shutdown request.

## Reproduction and storage

Run from `C:\Users\user\Downloads\386-direct-kernel-lab\r10e-admission`, choosing an unused case name. Existing Python,ROM and binaries are sufficient. Reuse preserves a verified64KiB-block delta before moving the single closed private disk. No full image copy or media download is required.

```powershell
python -B -X utf8 source/build_pixels_guest.py --mode8 --cm-probe
python -B -X utf8 source/reuse_private.py me-graphics-8 me-graphics-9 guest-expanded-pixels
python -B -X utf8 source/run_me_graphics.py me-graphics-9
python -B -X utf8 source/analyze_me_graphics.py me-graphics-9
```

Acceptance assertions are in source/finalize_me_validation.py; update its explicitly bounded case for a new reproduction. Read older checkpoints with checkpoint_view.py without restoring a disk. Preserve base/pack/block/final hashes before any future private restoration. No historical image was regenerated; previous R6eISO build recipes remain unchanged.

R10e: 83.554 GB free initially; 155.316 GB free finally. Sampled project peak: 1.106 GB; maximum net growth: 1.106 GB. This continuation net growth: 8.86 MB. Other projects also affect free space.

## Evidence

[Final acceptance / aceptación final](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-8/validation-final.json)

[Exact pixel and49-case analysis / análisis gráfico](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-8/graphics-analysis.json)

[Native resource restoration / reparación nativa](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-native-resource-restore.json)

[FE/Me configuration comparison / comparación](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-FE-display-profile-comparison.json)

[Case7 reconciliation / reconciliación](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/windows/me-graphics-7/validation-reconciled.json)

[Storage / almacenamiento](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/Me-Cirrus-validation-storage.json)

[Protected references / referencias protegidas](C:/Users/user/Downloads/386-direct-kernel-lab/r10e-admission/reference-preservation.json)
