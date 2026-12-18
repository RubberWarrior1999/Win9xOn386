# Me KERNEL32: selectors, dispatch and reversibility

The R6e ISO remains unchanged. No candidate DLL was written or admitted.

Me-KERNEL32-complete-delta-and-inverse-recipe.json certifies the full delta: 36 changed bytes in the original prefix, comprising six DWORD header fields (10 differing bytes) and four fast-body windows (26 bytes). The appended page is 4096 bytes, with a 576-byte helper allocation extent and 3520 trailing zero bytes. Restoring the recorded fields/windows and truncating the certified page reconstructs the exact stock SHA256 in memory. No other differences were found.

The active ISO DLL (SHA256 4e19efef794556346001c8f6bd3faac6a8e34b2e34b18fc5842890d57bb52ca6) differs from installed Me11. Do not transfer timings or invocation counts between them. FE/SE active ISO KERNEL32 files are entirely stock.

The four operation detours are at RVA 431F, 4346, 4383 and 43B0; their helpers begin at 83000, 83090, 83120 and 831B0. Padding following unconditional jumps is not executed and is not counted as cycle savings. The original initializer and default slow pointers are unchanged. Evaluating stock restoration does not require introducing another initialization selector.

Me-ISO-public-Interlocked-dispatch-controls.json records 240 paired controls using actual initializer/API/helper bytes, four values and RW/RO/absent targets. GetWinFlags, ID/AC writability and CPUID leaves are explicit model inputs. Slow routes stop at their actual entries; no VxD service is replaced with an assumed success. These are Unicorn fixtures, not native Windows measurements.

With the correct WF_CPU386 bit, both DLLs keep slow pointers and never enter the CPU helpers. No per-call 386 saving is claimed. The 48 wrong-CPU-flag negatives show that stock may reach an unsupported opcode whereas the guarded ISO falls back; they do not predict the real #UD handler outcome. Four further negatives expose private-stack exceptions: the guard faults on an absent lower stack page while stock returns. Exception equivalence is conditional.

The expanded declared-root scan finds one absolute JMP read and one initializer write per dispatch slot. Exact raw literals agree. It retains 160/160/165 unresolved transfers in FE/SE/Me and does not exclude computed pointers or external writers. Initialization publication code and values are unchanged; this is identity evidence, not a new loader-serialization proof.

Eight intentional overlapping windows per DLL use B8 33 C0 FE 00. An alternate entry inside the immediate executes XOR EAX,EAX; INC byte [EAX], triggering its intended invalid access. KERNEL32-overlap-diagnostic-protected-regions.json protects 24 regions with 144 local machine controls. Neither entry may be optimized as dead code or reused as padding.

Potential savings are 4096 file/image virtual bytes and removal of four CPU helpers/detours, with .rsrc permissions restored from 60000040h to 40000040h. Resident working-set and system throughput improvements remain unmeasured. Native timing, live binding, indirect-entry closure, Windows recovery, installation, reboot, applications and stability remain gates. The isolated selector PIT bank must not be reported as an API or whole-Windows speedup.
