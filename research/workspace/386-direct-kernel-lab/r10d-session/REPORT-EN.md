# Windows 9x R10d research checkpoint

2026-12-06T09:28:51.099959+00:00. All 3 R6e ISOs, Strict archives and retained source disks remain unchanged. No new Windows optimization or ISO was promoted. Work ran offscreen with at most 1 Windows VM and 2 small ROM VMs, below normal host priority.

FE completed 12 phases, retaining 49 legacy matrix regressions and adding 80 cases. FE-A3 compared 655, 360 complete BGR pixels with 0 differences; the comparator detected an injected bit difference. It generated 573 objects and 177 complete CFG forms, 61 more than R10c's 116. FE-A1/A2 produced 575 objects; these populations are distinguished.

All 25, 897 generated page faults were captured without drops and retried successfully:12,842 error 4,12,843 error 5, 143 error 6, 69 error 7. Original GPR, DF and materialized arithmetic flags were restored. 25,875 faults took the bank-update arm and 22 range-rejected faults chained to the previous handler. Every bank-update event satisfied the observed selector relation. The handler's self-modified SUB immediate is protected state, not constant/free space. A separate SMT contract requires bank<16 for the actual Cirrus four-bit register; bank16 truncation remains a counterexample.

The same-base/same-CR3 reset analysis covers 4, 635 source-object19 copies with 209 complete zero-fill witnesses. This closes byte independence at those reset boundaries, not every later consumer, alias or concurrency path. v3 captured 519 first-window changes and 3, 900 REP stores without drops.

The local synthesis expanded 157 DF0 prototypes to 195 over FE-A2,1,214 cumulative potential bytes. Persistent certified bytes, installed transformations, helper reintegrations and removed Windows trampolines remain 0. DF1 biased-store fault counterexamples remain rejected. No shared bytes are transferred across modules or generated lifetimes.

Historical SMT replay reproduced 246 queries after separate feasible-domain checks. The current 377-file inventory reproduced 326 UNSAT and 51 SAT results, including negative controls.816 scalar-reference/Unicorn string tests matched final RAM/GPR/flags; 144 CMPS cases retain unresolved read ordering. A separate offscreen Am386/DX2 Ring0 RAM fixture compared complete32-pixel kernels at four page boundaries, with 8 paired faults/retries perCPU and exact results. These fixtures are not Windows, Ring3, MMIO, COW or concurrency certificates.

## USE16 timing, cycles saved in the 86Box model

The accepted common-caller-r2 protocol preserves caller/body addresses, uses native NE alignment, untimed state controls, A/A, ABBA/BAAB and unroll 1/4/16. All outliers remain. The table selects unroll 16; it is not physical hardware or Windows throughput.

| CPU | IMUL ×−6 compact | ADD+LEA fast | 2194 compact16 | 2194 C7 exact 17 |
|---|---:|---:|---:|---:|
| Am386 DX-40 | 2.0011 | 6.1261 | 0.0000 | -1.9970 |
| Intel 486DX2-66 | 0.9958 | 9.9988 | 0.0000 | 0.0000 |
| Intel DX4-100 | 1.0026 | 10.0056 | 0.0000 | 0.0000 |
| Am5x86-133 | 1.0094 | 9.9851 | 0.0000 | 0.0000 |
| Am5x86-160 experimental | 1.0149 | 9.9851 | 0.0000 | 0.0000 |

Keep both compact IMUL−6 and fast ADD+LEA in Pareto. The 16-byte2194 version saves 1 potential byte but no reproducible cycles under the corrected layout; exact 17-byteC7 regresses on Am386. Source bytes, NE/file offsets and fixup overlap checks for all 3 systems are in arithmetic-sites-three-systems.json.

FE-A3 reconciles 2,341,152 attempts with 2,315,255 completed instructions/REPs and 25, 897 aborts. Generation and execution counts remain separate. Generation-time cost and amortization have not been measured accurately; no dynamic optimizer is installed.

All 3 stock DIBENG constructors passed structural NE/fixup/fastload checks. Me-A1 completed the 12-phase hash workload under actual VGA4 bpp, with qualified DIBENG calls. Native Cirrus installation remains incomplete: the last class-installer attempt returns error 2, after a separate successful driver-key/INF-registry experiment still left VGA active. These are configuration failures, not established Windows crashes. There is no retained installed SE disk and no SE runtime claim. No installation media was downloaded or historical disk regenerated.

A content/read/decode cache improved the 573-object host analysis from 8.687 s to 2.150 s median, 4.04×, with exact complete result equality and no removed gates. This is an instrumental improvement.

SSD free:68.772 GB initial, 82.635 GB final; project net growth1.432 GB, sampled peak1.805 GB. Other projects affect global free space. Two private raw disks remain; older current-session states are verified zlib deltas. Protected source hashes and streamed Strict decompression hashes all match. No media is duplicated in a documentation ZIP.

Global code/data observers, indirect entries, bank callback ownership, variant exception/concurrency contracts, CPU selection and new-variant Windows stability remain open. The Spanish report and persistent queue distinguish completed, conditional and unexecuted work.

[Full Spanish report](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/REPORT-ES.md>) · [Reproduction](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/REPRODUCTION.md>) · [Storage](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/storage-summary.json>) · [Queue](<C:/Users/user/Downloads/386-direct-kernel-lab/r10d-session/queue.json>)
