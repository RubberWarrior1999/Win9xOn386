# VWIN32 CompareExchange:32-byte Performance alternative

Status:local contract demonstrated;not admitted.No Windows module,disk or ISO modified.

FE/SE object1:1B18h;Me object1:1B20h.All three versions share the same32-byte block.

Original:`8b5424048b74240c8b5c24108b4c24148b063bc175048bc1891e89421cc21400`

Alternative:`8b5424048b74240c8b5c24108b4c24148b4426003bc17502891e89421cc21400`

The load at+10h changes from `8B06` to `8B442600` (`MOV EAX,[ESI+0]`,no-index SIB,DS).CMP moves+12h to+14h;JNE moves+14h to+16h with displacement02h.The redundant MOV EAX,ECX at+16h is removed only under the equality guard.The target store(+18h),Client_EAX store(+1Ah),RET14h(+1Dh) and initial target load retain their original addresses.Full registers,FLAGS and ordered access states are compared without anEIP mapping.

Evidence:51normal UNSAT queries;51UNSAT queries with arbitrary common data-memory interference before every access;1,224paired machine controls across17layouts and3systems,including aliases,RO/unmapped pages and boundaries.Interference does not mutate registers/flags/code and does not establish physical split-access behavior or stronger atomicity.

Entry review reuses the already verified CFG(all101Win32 functions plus DDB roots):zero known references to+10h..+17h.Fifteen unresolved transfers per version and external code observers remain open.No universal closure is inferred from absence of matches.

The prepared ROM passed8RAM-only state controls and384synthetic-I/O slots.These are not PIT measurements.The bank separates equal/unequal paths,alignments0/8,fiveCPU profiles,A/A andABBA/BAAB with identical caller/body addresses.A common unreachable RET follows the32-byte body in the ROM only;it is not part of a module patch.

Intel80386 lists2cycles for register-register MOV.Deleting it is not a measured net2-cycle saving:the load uses two additional bytes,and SIB/disp8/prefetch costs require measurement,especially on inequality.Reference:https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm

Pending:native timings,fresh Windows path frequencies,complete indirect-entry/code-observer closure,Windows decoder/recovery,physical split exceptions and regressions.Me12's prepared counters include worker entry,equality MOV and both stores,but no counts have been collected.No weights are fabricated.Native486+ profiles and Strict references remain unchanged.

Reproduce local proofs with source/prove_win32_compare_exact32.py,source/qualify_win32_compare_exact32.py and source/prove_win32_exact32_interference.py.Prepared PIT source comes from source/prepare_win32_exact32_pit_r2.py(already written;do not overwrite);RAM qualification:source/qualify_win32_exact32_pit_memory_r2.py.All earlier sources and negative preflights remain available.Do not launch generated_win32_exact32_pit.py directly:use the original shared coordinator after current priorities.
