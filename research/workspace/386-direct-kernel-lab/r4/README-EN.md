# Windows 98 FE, 98 SE and Me: 386 ISA revision R4

December 2, 2026. R4 integrates **thirteen additional kernel CAS caller-loop alternatives across five binaries**, preserving the R3 repairs. All three ISOs were built and file-verified. **Not every possible CAS path has been exhausted or proved. There were no new 86Box boots or complete guest installations.**

## Accepted changes

| System | File | Head | CAS call | Fallback operation |
| --- | --- | --- | --- | --- |
| 98fe | acpi.sys | 0x592 | 0x59f | LOCK OR |
| 98se | acpi.sys | 0x60c | 0x619 | LOCK OR |
| me | acpi.sys | 0x5ea | 0x5f7 | LOCK OR |
| me | ks.sys | 0x35f6 | 0x3600 | LOCK SUB |
| me | ks.sys | 0x361a | 0x3624 | LOCK SUB |
| me | ks.sys | 0x3640 | 0x364d | LOCK SUB |
| me | ks.sys | 0x3667 | 0x3674 | LOCK SUB |
| me | ks.sys | 0x4377 | 0x4381 | LOCK ADD |
| me | ks.sys | 0x4397 | 0x43a1 | LOCK ADD |
| me | ks.sys | 0x4c2a | 0x4c34 (EDI) | LOCK SUB |
| me | ks.sys | 0x4c4f | 0x4c59 (EDI) | LOCK SUB |
| me | nic1394.sys | 0x657a | 0x6585 | LOCK OR |
| me | nic1394.sys | 0x65a1 | 0x65aa | LOCK AND |

The alternatives contain four LOCK OR, six LOCK SUB, two LOCK ADD and one LOCK AND. Two KS subtract loops were discovered by tracking the imported function pointer through EDI; earlier direct-call lists missed them.

R4 modifies each calling retry loop, without turning the general InterlockedCompareExchange API into an unconditional exchange. On the 386, a protected native memory operation replaces the retry and reconstructs the full old/new register results, ACPI's saved local and final successful-comparison flags. No assumption that the old/new values are dead is needed.

PUSHFD/CLI protects the read/update; POPFD restores incoming IF, including IF=0. A final comparison reproduces the original flags. No unconditional STI or user-mode CLI was added. Only kernel SYS files are modified.

The CPU selector remains: the 386 takes the alternative; a 486 or newer uses original loop/helper instructions. EFLAGS.ID protects CPUID; EFLAGS.AC distinguishes a no-CPUID 486 from a 386. The native gateway relocates the displaced instructions and resumes the original body. A native retry may traverse the selector again; no timing benchmark was performed.

Protected alternatives assume one CPU, ordinary non-faulting RAM and operands disjoint from transient stack scratch. SMP, NMI, MMIO, DMA and page-fault safety within the protected region are not established. These are limits of the experimental patch, not results of instruction-emulation tests.

## Counts and provenance

There are thirteen changed caller/retry sites across ACPI in each OS, plus Me KS and NIC1394. Thirty-seven original instructions were displaced by gateways and retained on native paths. The original loop bodies contain 108 static instructions, excluding called helpers and dynamic retries. The thirteen selectors contain 611 static instructions; the alternatives contain 151, including thirteen exit jumps.

**These are not thirteen removed CMPXCHG opcode instances.** Callers share NTKERN helpers, whose original instructions remain for compatible CPUs and other callers. instruction-counts.json and build.json provide per-site bytes, RVAs, source/output hashes, relocations and destinations.

Byte comparisons against R3 baselines confirm that all other earlier bytes remain exact. Changes are restricted to the intended gateways and PE fields needed for section growth, relocations and checksum; new code is appended. binary-preservation.json records all five binaries.

## Validation and media

There were **106,496 original-loop versus final R4 PE-image comparisons**, through original continuations. Each OS's real NTKERN fastcall helper was verified byte-for-byte: ECX pointer, EDX desired value, stack comparand, EAX old-value return and RET 4. Compared state includes all GPRs, EFLAGS, target memory, live stack and ACPI's saved local.

Coverage includes 386, no-CPUID 486, CPUID 486 and Pentium profiles; IF clear/set; four alignments; boundary operands; RAM interference; and image bases 0x10000 and 0x1000000. The modeled context-preserving RAM update happens before native CAS or before CLI on the protected alternative when IF=1. This is not a complete Windows scheduler simulation.

Five cabinets were rebuilt. Microsoft FDI extracted and compared **242 members**, including unchanged files. Each ISO starts from the complete R3 image. All earlier ISO9660 and Joliet files were compared: 5,134 FE, 3,542 SE and 956 Me files per namespace. Only intended cabinets and notes differ. The interactive El Torito image is byte-exact; no user identity, organization or product key was added.

Final media in Downloads are Windows 98 FE - 386 ISA R4.iso, Windows 98 SE - 386 ISA R4.iso and Windows Me - 386 ISA R4.iso. ISO-build.json and adjacent SHA256 files identify them. No guest disk was modified.

## Expanded search

The pass examined 4,165 PE modules, including named and ordinal KERNEL32 CompareExchange imports. No additional ordinal CAS import appeared. Import-pointer propagation found ten new register-indirect calls; two became the new KS subtract alternatives. Eight others retain conditional or 64-bit comparisons.

A byte-position scan covered 3,117 kernel/segmented modules, leaving 414 nonrelocation/metadata matches. Of these, 369 were absent from the earlier linear inventory. All 24 newly suggested backedge neighborhoods failed to decode completely up to their candidate CAS and were rejected as pure retry proofs. Eighteen new kernel PE hits were identified inside another instruction's operand, ModRM or SIB. Such local interpretations do not exclude arbitrary overlapping entry paths.

The 393 previous CAS pending records were reconciled: 119 unresolved and 274 tentative pointer-flow contexts. Six additional PE enclosing-operand decodes were identified. NE table tracking now recognizes even-mask bounds, separately labeling grammar-derived seeds whose runtime entry remains unproved. Three apparent WIN87EM CAS positions cross word dispatch-table entries. Their original 16-bit dispatch instructions passed **7,680 input fixtures**, stopped immediately after dispatch without running a handler.

Recursive inspection extracted 34 nested cabinets and 1,786 members, including subdirectory names. Members were stored under hash-derived output filenames so supplied paths could not escape the work directory; original names remain metadata. There were 52 MZ instances, 34 absent from the outer inventory, with no raw CAS candidate or CompareExchange import.

The extended CMPXCHG8B scan found six raw matches: one relocation overlap and one CALL operand; two actual Me OLEDB32 retries compare both halves and change an upper counter; Me TCPIP conditionally clears a 64-bit value based on its low half. A single 32-bit primitive does not preserve those contracts. An IMAGING match remains an unresolved opaque code/data boundary. None was rewritten.

## Remaining uncertainty and reproduction

Counter limits, publication, ownership and state comparisons were retained. Earlier user-mode, fixed-exchange and bit-operation rejection decisions remain in force. A reconciled inventory does not turn unknown byte matches into proved routines.

Unknown indirect/generated or self-modified paths, opaque data/code boundaries and overlapping entry points remain. ASN.1 signed packages, external install sources and runtime-generated installed containers are not exhaustively decoded. R4 establishes thirteen improvements under the stated assumptions, not complete Windows compatibility.

Detailed search decisions are under [completion-review](../completion-review/README-EN.md), alongside R4 tests.json, helper-source-proof.json, instruction-counts.json, binary-preservation.json and CAB-verification.json. source/ contains scripts. Reproduction requires the originals and existing laboratory; another complete copy of all extracted originals is not included. Main order: discovery/raw/NE/nested, build, tests, preservation, media-prepare, build_cabinets, isos and finalize. Previous sources/hashes are retained in the referenced R3 package.

iteration-log.json distinguishes passes: eleven initial loops, then two new indirect sites. The first test process was interrupted to remove redundant file reads, without a semantic assertion failure; the eleven-site and final thirteen-site passes succeeded. Preliminary eleven-loop R4 ISOs were replaced by the final thirteen-loop images.

Primary instruction reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf). Specific sites, outcomes and hashes come from local binaries.
