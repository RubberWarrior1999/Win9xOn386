# Street Chaves FPS on Am386 DX-40

UTC: 2026-12-10T01:17:34.832231+00:00

The original integer field feeding FPS= recorded [1]. The same counter's unrounded rate was **0.710003 per second**, ranging from 0.630120 to 0.740192. 9 post-transition combat windows were accepted: 9 dispatches in 12676 native clock milliseconds. The aggregate is duration-weighted.

Configuration: 86Box7.0, Am386 DX-40,387coprocessor,32MB,Cirrus GD5422 ISA,640×480×8 desktop and400×300 game window. Chaves.exe retains its original hash. TDXTimer measures dispatches against winmm.timeGetTime, not independently verified presented frames. Controller holds and host wall-clock throughput are not guest FPS. Quake was not tested.

TDXTimer+28h was read only after +40h matched the producer tick. Original446B06 retains EAX=count×1000,EBP=interval,EBX=tick,ESI=timer;446B1B publishes the x87 FISTP result. Original code, Ring3/USE32,FS/CR3,Sender,VMT,DS base/completed original accesses,PDE/PTE permissions, committed publication and uncensored records were checked. Nonpresent-PDE reads remained pending, without page repair or Windows-failure classification; FPS-read-pending.json is preserved. Physical reads used the captured CR3 without guest calls, debugger traps, page repair or game changes. The first post-combat publication was excluded; consecutive windows were required.

| # | Counter | Count | Window (ms) | Count/s |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1364 | 0.733138 |
| 2 | 1 | 1 | 1386 | 0.721501 |
| 3 | 1 | 1 | 1351 | 0.740192 |
| 4 | 1 | 1 | 1363 | 0.733676 |
| 5 | 1 | 1 | 1435 | 0.696864 |
| 6 | 1 | 1 | 1361 | 0.734754 |
| 7 | 1 | 1 | 1587 | 0.630120 |
| 8 | 1 | 1 | 1415 | 0.706714 |
| 9 | 1 | 1 | 1414 | 0.707214 |

As a separate supplement, closed Me10 records reconstruct 94 older windows at 0.713684/s; its integer field had not been captured. Those data are not pooled with this run or treated as an identical-initial-image A/B.

The initial controller used unsupported ml off at0ms; its successor omitted the w9f_enabled observer gate. Both defects and uncaptured intervals are retained as instrumentation results, not Windows failures or execution negatives. The same VM21536 was preserved; only the controller was replaced, and the fresh signed helper/completed native phases were revalidated. Those recoveries did not reboot Windows or relaunch the game.

Original Esc exited0; the helper recorded zero errors, native Windows shutdown was verified and the sole VM/controller closed. Both private disks have exact deltas with full byte-by-byte reconstruction checks; no additional RAW pair was created. ISOs,Strict references and master disks passed the final audit. No new Windows optimizations were integrated.

Initial SSD free 350187106304 bytes; final 344067244032; sampled minimum 344067244032. Me11 net growth 42512384 bytes; peak sampled whole-project allocated bytes 1906311168. Largest files/paths are in Me11-storage-final.json; the RAW pair was reused. Other projects' shared-storage changes are not attributed to this trial.

Evidence: Me11-FPS-analysis-final.json,Me11-FPS-windows.csv,Me11-counter-static-contract.json,Me11-final-native-journal.json andMe11-checkpoint-05-final.json. Native data and captures remain separate from theoretical cycle estimates. No ISOs were rebuilt; all tests ran without visible windows.
