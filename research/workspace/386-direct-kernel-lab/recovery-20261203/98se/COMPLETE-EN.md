# Windows 98 SE complete patch history and ISO recovery

The retained installation image is **R6e experimental**. This guide consolidates the instruction history, offsets, CPU routes, known limits and recovery procedure through R9 on 3 December 2026. Historical reports keep their original dated claims; the current retention state is governed by the cleanup report in this recovery folder.

## Retained media

ISO: `Windows 98 SE - 386 ISA R6e experimental.iso`, 661391360 bytes. SHA-256: `8aa173fea20f572198c4a3fbec4f28cfe8abd12f8aee724b7653821349c1a52d`.

Latest existing installed test HDD: No installed SE HDD image exists in the inspected local project folders. The ISO is retained; no empty disk is labelled as an installed system.

SE inherited the complete runtime repair set, including nine DLLs, rather than an installer-only bypass. Java recovery material and interactive identity are retained. The user previously completed an SE installation, but its current HDD image could not be located and is not certified by a later ISO build.

The ISO is not the HDD. Recovering installation media does not recover deleted old guest data or saved VM states. Retained FE/Me disks predate a complete fresh R6e install and must not be described as such.

## CPU selection and compatibility semantics

The compatibility path is intended for a 386. EFLAGS.ID is probed and restored before CPUID. A usable leaf 1 with family 4 or greater selects native instructions; without CPUID or a usable signature, EFLAGS.AC distinguishes the 386 from a no-CPUID 486. A no-CPUID 486 takes the native path. The temporary AC probe uses an aligned stack and restores the original ESP, registers and flags. An ordinary CPU-name registry label is not the selector.

Original BSWAP, XADD and CMPXCHG instructions remain available on the 486-and-later compatibility routes. This does not mean every byte of every 486 path is stock: the separately proved portable VGA arithmetic edits apply without a CPU selector. R6 moves selected hot choices to module initialization; it does not remove every older per-operation guard throughout Windows.

BSWAP on a 386 is implemented with native byte swaps and rotates, preserving required flags, commonly PUSHFD / XCHG low-byte,high-byte / ROL register,16 / XCHG low-byte,high-byte / POPFD. A trampoline is used where the original two-byte slot cannot contain the sequence. BSWAP grouping is not approved merely because final registers match: intermediate memory-fault contexts can expose the difference.

XADD is replaced by a single LOCK ADD only when the returned old register value is proved unused. An explicit zero displacement can fill the original encoding length: F0 0F C1 01 33 C0 becomes F0 01 41 00 33 C0 at the selected WBEM return path. Other XADD cases reconstruct the old/new result and flags. In kernel protected sequences, PUSHFD/CLI and restoration retain incoming IF, including IF=0; there is no unconditional STI. User-mode components do not receive CLI.

CMPXCHG is conditional. Fixed-exchange retry loops can use XCHG only when the entire loop, old-value return, success flags and concurrency conditions permit it. Arithmetic/bit loops may use LOCK INC/DEC/ADD/SUB/AND/OR after whole-loop analysis. KERNEL32 InterlockedExchange already uses XCHG and is retained. InterlockedCompareExchange is not globally changed into unconditional Exchange. CMPXCHG8B keeps its full 64-bit semantics; INVLPG receives no new R6–R9 optimization allocation.

Protected kernel shortcuts have a uniprocessor, ordinary-RAM contract. NMI, DMA, MMIO, SMP and arbitrary page-fault handlers are not certified by these tests. IF=0 shortcuts in RT are not assumed safe with IF=1: that route retains the original loads/branches and protects each conditional atomic update separately. These constraints remain part of the patch, including the maximum-performance research line.

## Historical phases and scoped counts

The installation work first bypassed the installer CPU gate, then repaired incompatible runtime instructions and registration failures. SYSDM later gained real detection instead of a temporary registry label. Me's AC detection was corrected rather than returning a fabricated 486 result. SE required nine runtime DLLs, MSXML/MSJAVA repairs and Java package recovery after SYSMD/CAB-copy and registration failures. The historical reports preserve the original messages, modified instruction bytes, helpers and recorded attempts.

The historical Me inventory counts 72 incompatible instruction instances: 41 CMPXCHG, 16 XADD and 15 BSWAP, including a preventive MSJAVA site. It separately counts entry-region instructions, installer changes and helpers. Two fresh Me installation lineages and fourteen runtime stages were recorded; there is no invented total of every manual restart. These are historical counts, not the current total after later driver expansion.

CPUID selector v2 superseded the first selector, which also sent a 486 to the fallback. R2 expanded BSWAP and safe exchange/add handling. R3 integrated 55 updated binaries across the systems, serving 1,570 original BSWAP instances including prior conversions. R4 added thirteen kernel caller-loop alternatives across five binaries: four LOCK OR, six LOCK SUB, two LOCK ADD and one LOCK AND. These are thirteen loops, not thirteen deleted generic CMPXCHG opcodes.

R5 added 63 same-size runtime VGA.DRV SHL register,1 → ADD register,register changes per system, 189 overall, and four Me RT.SYS CAS paths. The VGA proof requires every decoded successor to overwrite AF before an observer; an arbitrary SHL→ADD edit does not satisfy that requirement. All defined CF/OF/SF/ZF/PF match and operand memory/port accesses are unchanged. Installer MINI variants remain unchanged. The Intel reference saving is one execution clock per executed replacement; no global graphics speedup is established.

R6 through R6e added three load-time GLU x5→LEA edits per system, eighteen 1394BUS dispatch bypasses per system, an ACPI caller-body reintegration per system and an exact-length WBEM LOCK ADD reintegration per system. Across all three there are six helper reintegrations and 54 dispatch bypasses, avoiding 72 hot transfer edges. This is not 72 physically deleted trampoline bodies. BSWAP/ACPI initialization reuses 1,524 producer-owned bytes without growing those six modules. Compact import metadata reclaims 24,576 file bytes relative to earlier R6 DLL prototypes, not relative to stock.

R6e withdraws two proposed GLU x3 edits per system because flags may be visible before a memory fault; it retains only the three x5 sites. R6b was found to contain stale R6 CAB payloads and was superseded. These earlier images remain identifiable recovery snapshots, not recommended releases.

R7 audited exception/debug equivalence. R8 investigated LEA, MOV/MOVZX, 0x66/0x67 and code-vs-jump-table evidence. R9 introduced the separate maximum-performance criterion, full/partial-register bit-vector modelling, bounded synthesis, normalized proof caching and per-CPU PIT tests. Old TF/#DB traces may differ in R9, but functional, atomic, memory and exception constraints remain. No new R7/R8/R9 Windows binary optimization was integrated into the active R6e ISOs.

R9's bounded priority pass reviewed 13 module hashes and obtained 124 unique local UNSAT alternatives. Its 229 timing rows include isolated controls; they are not Windows performance measurements. The DIBENG USE16 mask-order candidate reduces 17→16 bytes and saves about 2.011 interpreter cycles per call on the Am386 fixture, with ties on DX2/DX4/Am5x86. It is still pending all-entry, relocation, fetch/handler and installed-system validation, and is not in the ISO.

## Architectural and media checks

Addresses must be interpreted with their recorded coordinate: PE RVA is not automatically a file offset; NE segment:offset is not a flat RVA; LE/VxD object/page offsets depend on loader metadata. Apply a patch only to its recorded SHA-256 and expected original bytes. Preserve relocations, all direct/indirect/shared entries, full and partial registers, needed flags, stack ABI, segments and exception state. The central ledger deliberately retains overlapping phase records instead of presenting their sum as a number of changed instructions.

CAB work preserves whole logical-folder chains, filenames, ownership, continuation relationships, frame cuts and adjusted offsets. Earlier complete main-media FDI extraction covers 71 MSCF cabinets/6,491 member instances in FE, 77/6,980 in SE and 24/6,670 in Me, composed with subsequent changed-folder checks. Me CATALOG.CAB is a byte-preserved non-MSCF passthrough. ISO9660/Joliet files and the interactive El Torito boot image were checked. The latest media do not hardcode an owner, organization or product key. A host extraction or a byte-exact regeneration is not a new Setup or driver-workload test.

Historical user-completed installations are distinct from later generated media. FE/Me strict-GLU clones booted and load-tested the three selected GLU sites. A complete fresh R6e installation, all-device workloads, prolonged stability and a reproducible whole-Windows speedup remain unestablished. No missing SE disk is replaced with a synthetic claim of an installed system.


## Exact instruction and offset records

This system has 2110 indexed phase/proof/context records, including overlapping versions. `instructions-offsets.json` retains full original/new encodings, input/output hashes, helpers, selectors and the exact source JSON path. `OFFSETS.md` provides the readable index. `../instruction-offset-ledger.json` also retains common or unresolved-system records. None of these record totals is an additive global instruction count.

The runtime VGA producer records exactly 63 accepted sites here, with NE segment offsets, physical file offsets and AF-overwrite witnesses in the preserved `r5/vga-review/build.json`. The R6e module ledger records the following current-load edits and bodies; full initializer and metadata bytes remain in its JSON evidence.

| Module | Coordinate | Original | Replacement |
|---|---|---|---|
| GLU32.DLL | rva=0x13646; file_offset=0x13646 | `imul ecx, ecx, 5` | `lea ecx, [ecx + ecx*4]` |
| GLU32.DLL | rva=0x1364c; file_offset=0x1364c | `imul edi, edi, 5` | `lea edi, [edi + edi*4]` |
| GLU32.DLL | rva=0xf4ed; file_offset=0xf4ed | `imul eax, eax, 5` | `lea eax, [eax + eax*4]` |
| ACPI.SYS | entry_rva=0x60c | `8bd0500bd3b9d06201008945fcff15205d01003945fc75e8` | `9cfa8d0dd06201008b0189c209daf009198945fc9d3945fc` |
| WBEMCOMN.DLL | rva=0x1ed11 | `f00fc10133c0` | `f001410033c0` |
| 1394BUS.SYS | entry_rva=0x392 | `e9b9e00000` | `e943e10000` |
| 1394BUS.SYS | entry_rva=0x3e4 | `e907e10000` | `e991e10000` |
| 1394BUS.SYS | entry_rva=0x2b01 | `e98aba0000` | `e914bb0000` |
| 1394BUS.SYS | entry_rva=0x2efc | `e9dfb70000` | `e969b80000` |
| 1394BUS.SYS | entry_rva=0x2f17 | `e964b80000` | `e9eeb80000` |
| 1394BUS.SYS | entry_rva=0x2f95 | `e936b90000` | `e9c0b90000` |
| 1394BUS.SYS | entry_rva=0x2fef | `e92cba0000` | `e9b6ba0000` |
| 1394BUS.SYS | entry_rva=0x3033 | `e948bb0000` | `e9d2bb0000` |
| 1394BUS.SYS | entry_rva=0x46fa | `e921a50000` | `e9aba50000` |
| 1394BUS.SYS | entry_rva=0x4748 | `e973a50000` | `e9fda50000` |
| 1394BUS.SYS | entry_rva=0x5d76 | `e9e58f0000` | `e96f900000` |
| 1394BUS.SYS | entry_rva=0x5fed | `e90e8e0000` | `e9988e0000` |
| 1394BUS.SYS | entry_rva=0x7b20 | `e97b730000` | `e905740000` |
| 1394BUS.SYS | entry_rva=0x7cdd | `e95e720000` | `e9e8720000` |
| 1394BUS.SYS | entry_rva=0x81f4 | `e9e76d0000` | `e9716e0000` |
| 1394BUS.SYS | entry_rva=0x8204 | `e9776e0000` | `e9016f0000` |
| 1394BUS.SYS | entry_rva=0x8256 | `e9c56e0000` | `e94f6f0000` |
| 1394BUS.SYS | entry_rva=0x826e | `e94d6f0000` | `e9d76f0000` |


## Byte exact regeneration and rollback

The local recovery store contains **31 deduplicated ISO snapshots** across the three systems, including R3–R6e, earlier automatic-detection media and CPU-selector v2. Payloads occupy approximately 1.795 GiB, plus approximately 29.3 MiB of compressed layout data. The store is shared; keep the complete `iso-recovery` directory with this script.

The manifest preserves every file extent and every remaining raw byte, including directories, Joliet, boot catalogue/image and padding. Restoration uses Python standard-library code, the manifest, content blobs and compressed layout. It does **not** read the removed source ISO, rely on a temporary old builder, or change binary patch decisions. No old ISO or test HDD is hidden under another image filename.

```powershell
$recoveryScript = 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py'
python $recoveryScript list --system 98se
python $recoveryScript restore --release windows-98-se-386-isa-r6e-experimental --output 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\regenerated\98se-R6e-restored.iso'
Get-FileHash -LiteralPath 'C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\regenerated\98se-R6e-restored.iso' -Algorithm SHA256
```


Use a new output path; the tool refuses to overwrite an existing file. The expected SHA-256 is the retained ISO hash above. A fresh disk-write reconstruction was verified for each current system, in addition to virtual byte-exact reconstruction of all 31 snapshots. After deleting the old source ISOs, R5 was also written again and hash-verified for all three systems; those validation copies were then removed. All 31 archived releases were reverified after cleanup. See `../ISO-actual-regeneration-tests.json`, `../ISO-capture-verification.json` and `../post-cleanup-verification.json`.

To investigate a regression, list this system's release IDs, select a suitable earlier snapshot such as R5 or selector v2, and restore it into a different test filename. Keep the active R6e ISO until its replacement has the expected hash and the relevant install/boot/component checks pass. Do not choose superseded R6b or withdrawn five-site GLU prototypes merely because their name is newer than another baseline.

Snapshot restoration reproduces an existing revision. Developing a new patch revision is a different process: start from the exact original hashes, use the matching source/manifests for binary edits, preserve CPU routes and relocations, rebuild complete CAB folder chains, compare every changed-folder member with FDI, preserve both ISO namespaces and interactive boot identity, then validate the actual extracted final binaries and run guest tests. The archived source chain documents these producers, but old absolute-path scripts may expect deleted ISO names or historical temporary scripts; do not blindly run the old final builder after this cleanup. The tested recovery command above is the direct replacement for regenerating an existing release.

## Evidence and deletion scope

`../source-evidence.json` hashes the original audit inputs and their retained copies. `../history` preserves historical English/Spanish reports and JSON inventories; `../source-history` preserves producer/test scripts. Text copies record any product-key redaction; original sources are left in place. Exact applied counts and recorded attempt measures retain their original definitions and are not summed across reruns.

The cleanup removes older project ISO files, older installed-test HDDs and reproducible generated microbenchmark floppies. It retains this system's latest existing HDD, the R6e ISO, boot/source inputs required by legacy reproduction, original/extracted sources, patch binaries, CABs, scripts, manifests, test logs and the deduplicated recovery store. Other operating-system projects and Google Drive files are outside this local cleanup. See `../cleanup-plan.json` and `../cleanup-report.json` for exact paths and measured byte totals.
