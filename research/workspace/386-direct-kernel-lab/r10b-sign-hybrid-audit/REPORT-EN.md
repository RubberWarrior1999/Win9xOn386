<!-- latest-dibeng-audit -->
December 4, 2026 update: corrected graphics comparison passed; template audit and independent 386-recipe family documented. Superoptimization remains in private prototypes; R6e ISOs and strict disks were not changed.

[Superoptimization](SUPEROPT-EN.md) · [Templates and recovery](TEMPLATES-EN.md) · [Fastload and faults](FASTLOAD-EN.md) · [Memory investigation](MEMORY-EN.md)
<!-- end-latest-dibeng-audit -->

# R10b — sign fusion, hybrids, NMI reachability and Cirrus

Research-only revision for Windows98FE,98SE and Me. No new OS binary or ISO has been promoted. Strict references, R6e ISOs and original CPU routes remain intact. All emulator tests are hidden. There is no installed SE HDD; no SE Windows frequency is fabricated.

## Retained Pareto frontier — DIBENG.DLL segment1:09C3

Original USE16: `F7 D8 6B C0 06 03 F0` (7 bytes).
Compact: `6B C0 FA 03 F0` (5 bytes).
Fast: `F7 D8 01 C0 67 8D 04 40 03 F0` (10 bytes).

```
NEG AX                  IMUL AX,AX,-6        NEG AX
IMUL AX,AX,6            ADD SI,AX            ADD AX,AX
ADD SI,AX                                   LEA AX,[EAX+EAX*2]
                                            ADD SI,AX
```

Both nondominated Performance alternatives are retained: compact IMUL -6 and faster ADD+LEA. Z3 proves all eight complete GPR parents and final CF/PF/AF/ZF/SF/OF for the compact sequence without operand assumptions. The final ADD determines the observable arithmetic flags. 1024 independent Unicorn USE16 pairs, including AX=8000h, passed. Performance permits different intermediate stepping events.

Measured approximate 86Box-interpreter cycles saved per invocation:

| CPU | IMUL -6 | ADD+LEA |
|---|---:|---:|
| AMD Am386 DX-40 | 2.011 | 8.012 |
| Intel 486DX2-66 | 1.006 | 10.001 |
| Intel DX4-100 | 1.006 | 9.973 |
| AMD Am5x86-133 | 1.006 | 9.945 |
| AMD Am5x86-160 | 0.939 | 9.923 |

Native protected USE16, CS.D=0, exact encodings,16 alternating AB/BA samples of1000 calls. PIT quantization explains the small Am5x86-160 discrepancy. These are model measurements, not physical-hardware or Windows throughput improvements. Intel separately documents register NEG=2, register ADD=2, immediate8 IMUL=9–14 with early-out. Prefix/SIB and whole-sequence costs must still be measured.

The two saved bytes are gross savings, not certified usable space. Compact code moves ADD from09C8 to09C6 and ends at09C8: merely writing five bytes leaves the original ADD at09C8 and executes it twice. Whole-block layout, indirect entries, fixups and instruction-fetch/fault recovery must be closed before integration. Full NE fixup field spans do not overlap the source window in either DIBENG version. Native routes remain unchanged.

## Bounded arithmetic discovery

The preserved decoded inventory contains5498 hash-distinct modules,465852 multiplication matches and73840 register/immediate IMUL matches; matches are not all proven reachable instructions. There are96 sign windows:36 NEG-before,22 NEG-after and38 consecutive constant products. The bounded NE pass proved42 local alternatives (5 sign,37 hybrid); the incremental PE32 pass proved36 alternatives before its350-query budget. These are proposals, not78 integrated sites or distinct functions. Indirect-entry closure remains open.

The generator covers actual coefficients, IMUL+LEA, two LEAs, shifts and k=a*b+c decompositions with actual USE16/USE32 encodings, including66h/67h bytes, full-register preservation and no assumed scratch registers. Full proofs reject flag or preserved-register differences. Double-width multiplication is not silently narrowed.

Four real USE16 windows and two methodological synthesis fixtures were measured across five CPU profiles. **All30 corrected comparisons were slower.** No hybrid is integrated. The first timing attempt is retained but excluded: some bodies modified the EDI loop counter and observed uninitialized ECX/EDX. The replacement uses a private RAM counter and resets all seven non-stack GPRs and input flags each iteration. The compact/ADD+LEA priority timings were not affected.

## Six Me CMPXCHG contracts

KS.SYS RVAs35F6/361A→LOCK SUB,4377/4397→LOCK ADD; NIC1394.SYS657A→LOCK OR,65A1→LOCK AND. `kernel-contracts.json` records all bytes, continuations, relocations and720 normal cases comparing original loop, existing R4 helper and proposed inline code, including GPRs, flags,IF,live stack and target. This is not a complete concurrency,COW or fault-recovery proof.

The16 injected external-writer counterexamples are **generic adversarial models, not executed Windows Me NMI paths**. Four also mutate a KS operand and change final target memory; other cases change registers whose continuation liveness needs separate checking. CLI does not mask NMI, and retry alone does not prove atomicity.

The actual PE investigation found no named NMI-registration import and no rooted INT20 service call in either module. It catalogued52 relevant registration/initialization/synchronization import calls in KS and6 in NIC, using ordinary WDM/NDIS,DPC,timer and deferred-work interfaces. Me NTKERN has no byte occurrence of the modern KeRegisterNmiCallback/KeDeregisterNmiCallback names. This is name evidence only; ordinal/private/dynamic interfaces are not ruled out. Direct entry/export predecessor analysis did not close the six loops' indirect callback entries. A nearby export is not assigned as a function owner.

The historical Microsoft VMM DDK separates raw NMI handlers from deferred NMI events and restricts raw handlers to local locked VxD data without VMM-service calls. It does not establish a supported raw-NMI writer into unrelated WDM objects. **No actual raw-NMI writer to the six locations was identified.** Exhaustive absence across every installed VxD chain, debugger, third-party driver, alias and DMA path is not proved. The candidates remain pending memory/object, initialization,IF and exception contracts; they are not rejected on the false claim that a stock Me NMI writer has been demonstrated.

## Cirrus and admissible frequencies

`cirrus-pair/preparation.json` and `mode8-pair/preparation.json` certify initially identical disks for Am386DX40 and Cx486DLC40 on the same ISA386 motherboard, memory, ROM and GD5422 ISA. The API pair explicitly requests640x480x8 after SetupAPI installation. Earlier unequal-state exploratory trials are not causal CPU comparisons; the accidental two-process/same-disk forced trial is explicitly invalidated.

The previous successful SetupAPI call still produced BITSPIXEL=1 and PLANES=4:640x480x4. Installation/configuration is not proof of an active Cirrus path. Watchpoints cover actual Cirrus,VGA and DIBENG entries, mask NE fixups and require at least32 matching live non-fixup bytes. No qualified bucket does not prove module absence.

Ordered exception files retain the first128 distinct #UD/#GP/#DF locations and targeted14F9 #PF with eight preceding instruction/GPR snapshots; overflow is reported. They are not complete instruction or page-fault traces. Early CPU-probe differences must not be called the first causal driver divergence. `Cirrus-findings.json` records final controls and limitations; no truncated trace is treated as exhaustive proof.

Until active driver, depth, successful operations and effective DIBENG execution are established,09C3's weighting frequency remains **unknown**. Failed16bpp VGA transfers, unqualified buckets and Cx486DLC controls do not become Am386 benefit estimates. No measured Windows speedup is claimed.

## Vetoes and byte allocation

A diagnostic-purpose regression shows that a nominally UNSAT constant fold can erase detection of a faulty MUL. The injected-failure fixture is ported from v56 methodology, not falsely attributed to Win9x. Relocated NE constants stay unknown unless provider/binding/addend are certified; KRNL386 ordinal114=8 was checked for all three systems. No raw MOV AH,0 byte-fixup example was found in946 caches. The29871 nearby-fixup contexts and213 nearby-diagnostic contexts are conservative review vetoes, not confirmed faults.

R10b adds zero certified reusable bytes, zero helper reintegrations and zero removed trampolines. Allocation priority remains XADD,CMPXCHG,BSWAP. DIBENG NE space cannot fund KS/NIC PE changes. Unknown frequencies are neither zero measurements nor approvals.

## Reproduction and recovery

The Spanish report supplies the complete evidence index. Scripts are under `source/`; `lab.py` identifies preserved tools and paths. `compact_proof.py`, `veto_regressions.py`, `nmi_reachability.py` and `driver_writer_paths.py` regenerate local evidence. Timing scripts refuse to overwrite completed results: use a new revision directory and adjust O in a copied script set. Launchers use QT_QPA_PLATFORM=offscreen and CREATE_NO_WINDOW. Never share an HDD between concurrent emulator instances.

R10b has no modified ISO to regenerate. Recover an exact R6e through the preserved store: `python recovery-20261203/recover_iso.py list --system 98fe` (or98se/me), then `restore --release <exact listed id> --output <new.iso>` and `verify --release <id>`. Keep blobs/layouts with the script and do not overwrite reference media. Recovery restores original extents and boot metadata and verifies SHA256 without rebuilding CAB chains. `FINAL-VERIFICATION.json` records unchanged media and reference hashes.

Primary references: [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm), [NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm), [ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm), [Microsoft VMM NMI DDK](https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/), hash-identified stock INF and binaries. The historical DDK contract is not a substitute for proving Me implementation reachability.
