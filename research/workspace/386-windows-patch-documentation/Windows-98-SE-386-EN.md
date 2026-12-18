# Windows 98 Second Edition on a 386 — patch report

## Status and scope

The first fresh installation reached 79%, then Setup could not find sysdm.cpl on the v1 CD. Media v2 was mounted without restarting; the error cleared and copy reached 80%. A consistent read-only FAT snapshot confirms that this retry copied original SYSDM.CPL, so the CPU-name modification must still be applied to the installed file after shutdown. Full installation, HDD boot and live CPU label remain unverified. The user will enter the SE key manually when requested.

This report covers the original English Windows 98 SE media supplied by the user, not FE or the Windows Me installation. The earlier SE experiment replaced a late JNE with JMP at W98SETUP.BIN file offset 0x4ACD; it had four isolated gate cases and no verified full installation. The present patch starts from the original SE files and does not retain that experimental late-branch change.

## Copy error at 79% and recovery with media v2

The first ISO stopped at 79% with "The file 'sysdm.cpl' on Windows 98 Second Edition CD-ROM cannot be found", source R:\WIN98. The earlier libmspack tests establish extraction integrity only: they did not establish compatibility with Windows 98 Setup. The exact legacy CAB-parser reason is not proven. The v1 CAB method below is historical and is superseded for this running installation.

Version 2 preserves every original CAB byte-for-byte and adds the patched SYSDM.CPL as a loose file in WIN98. It retains the same W98SETUP mask change. Both ISO9660 and Joliet retain 366 directories and 3,533 original files, plus one new file. Only W98SETUP.BIN changes among original payloads. The complete 1.44 MiB El Torito floppy and boot catalog parameters were verified identical. The original source and v1 ISO are preserved.

The new CD was mounted without rebooting. The dialog cleared and copy progressed to 80%. A read-only consistent FAT snapshot found WINDOWS\SYSTEM\SYSDM.CPL with the original binary hash, not the patched hash: this retry copied the original CAB member despite the loose patched file. Therefore v2 resolves this copy failure but does not yet establish automatic installation of the CPU-name modification. No new clean installation of v2 has been tested.

The prepared `apply_se_installed_sysdm.py` can check the installed file read-only, or apply the two audited JE changes with `--apply` after the VM has shut down. Apply requires exclusive Windows access to disk.img, validates the complete original file, saves a file backup, changes only four operand bytes without altering FAT metadata, and verifies the complete patched file afterward. It has been run in check mode only; application and the live CPU label remain pending. No fixed processor name is written to the registry. The instruction totals remain unchanged.

Three ISO-v2 builder runs were needed: the first rejected a changed Joliet filename case; the second rejected the inferred hidden boot-floppy length. The final build preserves original filename case and explicitly retains all 2,880 boot-floppy sectors, including the original single-sector El Torito initial-load parameter. These were builder checks, not guest crashes or fresh installation attempts.

Current recovery medium: `Windows 98 SE - 386 automatic CPU detection v2.iso`. [v2 ISO verification](SE-iso-build-v2.json), [installed file check](SE-installed-sysdm-check.json).

## Exact binary changes

| File | File offset | Before | After | Instruction |
| --- | --- | --- | --- | --- |
| W98SETUP.BIN | 0x2e6a | f606e65706 | f606e65702 | test byte ptr [0x57e6],6 -> test byte ptr [0x57e6],2 |
| SYSDM.CPL | 0x21f3 | 0f845d01 | 0f843dfe | JE rel16 |
| SYSDM.CPL | 0x25be | 0f8492fd | 0f8472fa | JE rel16 |

Totals: **3 original instructions changed at 3 sites**, comprising **1 TEST and 2 JE instances**; **5 changed binary bytes**, **0 added instructions**, and **2 modified binaries**. File lengths, NE segment tables, relocations and resources remain unchanged. CAB directory changes and ISO metadata are packaging changes, not additional x86 instruction patches. The diagnostic MBR is separate boot preparation and is not included in these totals.

The early TEST mask changes from 6 to 2: the setup flags for a 386 pass while the 286 still fails. Start setup with `/NM /IS`; `/NM` sets the separate minimum-hardware guard at DS:0772 to zero. `/IS` skips ScanDisk; the test boot floppy additionally uses `/IE` to skip creation of a startup disk.

## Automatic processor identification

SE's original VMM32 DOS loader already performs a real EFLAGS AC check, at file offsets 0x1310–0x132F. Its caller at 0x18CB uses carry to distinguish a 386 and sets the 486 feature bit at DS:00D6 only on the 486 path. The loader and CPUID probe are left byte-for-byte unchanged. Transplanting Me's different loader patch would target unrelated SE code.

In SYSDM's existing non-CPUID name routine, an AMD vendor or missing/unknown vendor could reach the registry-writing block with an empty name. The two JE targets now return to segment 1 offset 0x0FB4, immediately after the existing GetWinFlags call: AX and DX are saved and the existing Intel non-CPUID family branch at 0x111F chooses `80386` or `80486`. Windows then writes its computed Identifier and the existing General page reads/displays it. No fixed `Identifier=80386` is inserted into the registry or installation batch. Intel's existing family path remains usable. The tests cover missing vendor, AuthenticAMD, GenuineIntel and UnknownCPU, not every historical vendor-specific probe.

The CPUID-capable fallthroughs remain unchanged. These two branch tests do not claim complete validation of every CPUID CPU model or every Windows component. Additional instruction compatibility repairs, if exposed during installation or runtime, must be audited separately; no Me runtime DLL substitutions were copied into SE.

## Historical v1 cabinet and ISO integration — Setup copy failure

SE splits `sysdm.cpl` across WIN98_25.CAB and WIN98_26.CAB. The original continued member is retained as `sysdm.old` in both cabinets, preserving its continued-folder offsets. A complete patched `sysdm.cpl` is added to an independent MSZIP folder in each cabinet. The new folder is inserted between the first and last original folders so the original LZX continuation and dictionaries remain valid. The original compressed CFDATA streams, set ID, cabinet index and previous/next links remain unchanged.

Native libmspack extraction checked **319 member instances across the two cabinets**: **315 other original member instances identical**, two exact patched SYSDM copies, and two exact reassembled original `sysdm.old` copies. The backup name is not referenced by Setup's file list. This validates native extraction, while actual Setup use is covered by the separate VM attempt.

Replacement CAB extents are appended to the ISO. ISO9660 and Joliet directory extents/sizes and volume lengths are updated, and the single setup-mask byte is changed in its original extent. Both directory trees retain **366 directories and 3,533 files per namespace**. All file payloads except W98SETUP.BIN and those two CABs are identical; the original boot catalog/image is retained. There are 57 changed bytes in the original ISO area, including metadata. The source ISO is preserved.

## Media and binary hashes

| Artifact | SHA256 |
| --- | --- |
| Original SE ISO | 2adfb46df8a9c7bbd2f67bff07461cc2f9d9ec8e01f0e112cb044c9e3e62f607 |
| Windows 98 SE - 386 automatic CPU detection.iso | 5e8770123b87058141f8a0129a64ee1bc6a7af39cbf48c6104efb4c14e08b880 |
| Windows 98 SE - 386 automatic CPU detection v2.iso | 92732b8f342b51d4ce858e67d9df213d66293e167eae79fb7f2a10955a18082e |
| W98SETUP.BIN original | b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7 |
| W98SETUP.BIN patched | fde946ee90d49d15e630caf7eb063b2452d5d324d27ac2937d9a47c06bd6c4d0 |
| SYSDM.CPL original | 644a554ca105959c1f92facbd0cfdcc7f7d7b5e2e75781aff6bf2f17e52fb140 |
| SYSDM.CPL patched | 29c2510c3df49ecaf4cd3933ac213b108accb3621a4e00d8276c6b86c42eed30 |


## Validation and attempts

- 8 early setup-gate cases: original/patched × 286/386/486/586.
- 2 `/NM` guard cases, enabled/disabled.
- 6 original CPU-name/General-page cases and 8 patched cases.
- 2 CPUID-capable branch fallthrough cases.
- 24 cases executing SE's original AC code and its caller: 386/486 × four stack alignments × three incoming feature masks. Unicorn's generic CPU is constrained with explicit 386 POPFD AC masking; this is an isolated model, not a full emulator boot.
- **50 isolated binary-path cases passed**, plus **2 separate diagnostic MBR boot-selection cases**. Registry/string/UI APIs in the name tests are modeled; the actual SE code performs the control flow and writes the computed value to that model.

Two development runs of the isolated harness stopped on harness checks before AC validation (an incorrect expected byte-span length and an oversized memory mapping write). Both were corrected; these were not VM crashes or additional installation attempts. The old experiment's four gate cases are historical and are not added to the new 50-case suite.

The first fresh installation reached 79%, then Setup could not find sysdm.cpl on the v1 CD. Media v2 was mounted without restarting; the error cleared and copy reached 80%. A consistent read-only FAT snapshot confirms that this retry copied original SYSDM.CPL, so the CPU-name modification must still be applied to the installed file after shutdown. Full installation, HDD boot and live CPU label remain unverified. The user will enter the SE key manually when requested. Fresh-install attempts for this revision: 1; completed installations: 0. These counts do not claim an exhaustive history of manual resets.

## 86Box test and use

The independent VM is `Windows 98 SE - 386 - automatic detection` under `win98se-386-audit/vm70`. It uses 86Box 7.0 alpha build 10294 from the existing hash-verified archive, ASUS ISA-386C, Intel i386DX 33 MHz, 387 FPU, 32 MiB RAM, ISA VGA, no network, a fresh 504 MiB FAT16 disk, and the patched ISO. Existing FE, Me and old SE disks are preserved. The batch file uses ordinary name/organization defaults and does not contain a product key.

The boot floppy runs `R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF`. The test disk MBR boots the floppy until IO.SYS exists, then boots the HDD; this avoids repeating Setup on every reboot. For another VM, mount the patched ISO, boot a suitable DOS/98 startup disk with a CD driver, and run `X:\WIN98\SETUP.EXE /NM /IS`, replacing X with the CD drive letter. After setup, open Control Panel → System and check for 80386. A complete install/desktop screenshot remains a separate required verification while the status above is pending.

## Reproduction and evidence

The SE audit directory contains `inspect_cpu_media.py`, `inspect_sysdm.py`, `dump_se_cpu.py`, `build_se_patch.py`, `test_se_patch.py`, `build_se_cabinets.py`, `verify_se_cabinets.py`, `build_se_iso.py`, `prepare_se_vm70.py` and `configure_se_batch.py`. Builders check original bytes/hashes; ISO and VM preparation refuse to overwrite existing results. Stop the associated VM before editing any disk or boot floppy. The original SE ISO is required for a rebuild.

Self-contained records: [binary changes](SE-patch-build.json), [path tests](SE-tests.json), [CAB build](SE-cabinet-build.json), [native CAB verification](SE-cabinet-verification.json), [ISO verification](SE-iso-build.json), [VM progress](SE-progress.json), and [source script hashes](SE-source-evidence-sha256.json). No product keys or Windows binaries are included in the documentation package.

## User name and organization — 6 October 2026

The current FE, SE v1/v2 and Me ISOs do not contain the test literals `386 Test` or `Org="Lab"` in ASCII or UTF-16LE. They have no MSBATCH.INF in the Setup source directory. The original sample at TOOLS/SYSREC/MSBATCH.INF on FE/SE is a recovery example outside that directory. SE's built-in El Torito floppy contains no MSBATCH and its AUTOEXEC does not reference one.

The defaults came from the external VM startup floppies: their MSBATCH.INF supplied Name="386 Test", Org="Lab" and Display=0. This was a test automation choice, not part of SYSDM or the ISO patch.

Three separate replacement startup images now use Name="", Org="", Display=1 and Express=0. They contain no supplied product key or computer-name prefill. Use the matching replacement floppy with the current ISO for a new installation. Its AUTOEXEC copies the blank answer file to C:\MSBATCH.INF before starting Setup with /NM /IS /IE. Source preparation scripts were also updated to permit user input rather than insert the test owner/organization. [Microsoft Resource Kit](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documents that Name/Org supply values and Display=0 skips the User Information page.

Original mounted floppies and already installed guest identity data were not changed. An installation that has already read the old answer file can retain those earlier values. The new images were checked by reading back their FAT files; live wizard presentation has not yet been tested. No CPU patch or ISO payload was changed.

Evidence: [ISO/old-floppy audit](setup-identity-audit.json), [three new startup images and hashes](interactive-boot-media.json), [source revisions](setup-identity-source-sha256.json). The separate startup ZIP contains the three corrected images; the documentation ZIP includes no Windows binaries or product keys.

<!-- SE_RUNTIME_UPDATE -->

# Windows 98 SE: MSXML and Java compatibility repair for the 80386

## Current verification

The original installation passed the file-copy stage and reached final settings. Setup displayed an MSXML load error, followed by Java Package Manager errors for `xmldso4.cab`, `dajava.cab` and `iejava.cab` (“Class not registered”). Acknowledging these dialogs skips failed work; it does not repair the components. After the OLEDB32 invalid-instruction fault, the original emulator was paused and closed. A full verified disk checkpoint was saved. Nine runtime DLL corrections and the separately audited SYSDM CPU-name patch were applied with exclusive access and exact readback. The original guest was restarted and reached the desktop; all twelve DLL registrations returned S_OK. Java recovery completion and the live CPU label remain pending. Revision 3 now contains these runtime repairs in the actual CAB members; see the media section below.

One preserved guest log verifies that patched MSXML loaded at `0x79350000` and `DllRegisterServer` returned `S_OK` on a 386 diagnostic clone. Seven diagnostic trial starts were made, and all were stopped. Subsequent baseline and confirmation trials did not reach the structured probe; the baseline captured `C0000005` in a KERNEL32 loader routine after an interrupted ScanDisk. These are inconclusive controls and do not prove that MSXML caused that access violation. No original error trace establishing a fault at the incompatible MSXML/MSJAVA instructions was captured. This count is diagnostic starts, not seven fresh installations or an exhaustive manual-reset count.

## Additional data-runtime corrections and captured failure

The original Regsvr32 Details dialog identified an invalid instruction in OLEDB32.DLL at `0x1F660202`. The captured `C000001D` record and exact installed binary map this to RVA `0x40202`, bytes `F0 0F B1 0E`: `LOCK CMPXCHG [ESI], ECX`. This is direct evidence for the OLEDB32 failure; it does not establish the cause of the earlier MSXML or Java dialogs.

Seven independently audited SE DLLs receive 22 inline CMPXCHG detours. Existing GetModuleHandleA/GetProcAddress imports resolve the verified 386-compatible KERNEL32 InterlockedCompareExchange service. Helpers preserve registers, stack, memory effects and arithmetic flags. Trampolines preserve displaced instructions; branch entries and relocation overlaps were checked. File lengths and import/relocation entries remain unchanged; used zero section padding is made executable and retained. Two load bases and two flag states are included in 22,528 semantic comparisons.

| DLL | CMPXCHG sites | Semantic cases |
| --- | ---: | ---: |
| ODBC32.DLL | 14 | 14336 |
| SHLWAPI.DLL | 1 | 1024 |
| MSADO15.DLL | 1 | 1024 |
| MSADCE.DLL | 1 | 1024 |
| MSDATL2.DLL | 2 | 2048 |
| OLEDB32.DLL | 2 | 2048 |
| SQLOLEDB.DLL | 1 | 1024 |

Together with MSXML and MSJAVA, nine DLLs bypass or replace 25 incompatible opcode instances: 24 CMPXCHG and one XADD. This is a count of incompatible opcode instances, not all rewritten surrounding instructions, changed bytes or added helper instructions. The separate installer and SYSDM naming changes are excluded. All nine runtime candidates and SYSDM were applied to the original disk with a full backup and exact readback; guest completion is still unverified.

The source-code audit found no CMPXCHG/XADD/BSWAP/CPUID candidates in SE VDHCP, VIP, VTCP or MSOERT2 executable sections. NTKERN contains both later-CPU instructions and adjacent 386 alternatives; its dispatch audit is unfinished, so native coverage is not yet declared complete. Two SQLOLEDB BSWAP-ESP patterns appear in a likely data region and were not blindly replaced. No full clean installation using media containing this combined set has been completed. Revision 3 now contains these runtime corrections; its fresh full Setup remains untested.

## Desktop recovery: missing Java package sources

The user confirmed that SE reached the desktop. The first combined recovery log records S_OK from all twelve DLL registrations, including MSXML, MSJAVA and OLEDB32. It then stopped inside the XMLDSO4 package callback while a dialog reported “The system cannot find the file specified”. A targeted FAT read found all three expected CAB source files absent. The earlier installed IEJAVA source had been readable before this recovery, so source availability must be rechecked after Setup.

The three exact original members were extracted through Microsoft FDI from WIN98_22.CAB (XMLDSO4 and IEJAVA) and WIN98_60.CAB (DAJAVA), restored to the original INF destination paths on the closed disk, and read back exactly. A second full disk backup preserves the desktop checkpoint. DLL corrections and startup configuration were retained. The complete recovery script now checks these source files and restores missing packages before boot. No new CPU instruction substitutions were required for this file-not-found error. Guest Java namespace checks and final startup cleanup still need confirmation after the restart.

## MSXML binary repair

Installed MSXML is identical to its original `WIN98_38.CAB` member: 512,000 bytes, SHA-256 `8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07`. All 121 direct imported functions/ordinals have exports in installed dependencies. This verifies copy identity and direct export availability, not every runtime dependency.

The helper at entry RVA `0x13D5` contains XADD at `0x13DD`; the helper at `0x194B` contains CMPXCHG at `0x1957`. Each entry gets a five-byte JMP to a position-independent wrapper. The wrappers use existing imports to resolve KERNEL32 `InterlockedExchangeAdd` and `InterlockedCompareExchange`, preserving return values, memory effects, callee-saved registers and stdcall stack cleanup. Volatile registers and flags follow the API contract. Original incompatible opcode bytes remain behind the detoured entries. Stub RVAs are `0x5E120` (164 bytes) and `0x5E070` (168 bytes). Code-section VirtualSize extends; file size, imports and base relocations stay unchanged.

Independent live page-table/code matching verified that the original SE KERNEL32 dispatch selects its 386-compatible VxD atomic services. KERNEL32 is not patched. There are 1,304 ABI comparisons at two load bases and 28,087 direct branch checks. Patched MSXML SHA-256: `9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e`.

## MSJAVA binary repair

Installed MSJAVA is identical to its original `WIN98_34.CAB` member: 942,080 bytes, SHA-256 `cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045`. Its real exchange loop starts at RVA `0x1448` and uses CMPXCHG at `0x1452`. The 18-byte body `8b4c24048b5424088b010fb11175fbc20800` becomes `8b4c24048b5424088bc287013bc0c2080090`, using an atomic memory XCHG supported by the 386. Nine bytes differ. This is one incompatible-opcode instance in one helper; the surrounding instruction rewrite is not nine instruction patches.

The replacement preserves EAX's old memory value, ECX, EDX, other registers, stack cleanup and the arithmetic flags of the successful original loop. It passed 8,256 semantic cases, including boundaries and random values, and 58,255 direct control-flow checks. No external direct branch enters the replaced body's interior; no relocation overlaps it. File size, imports, exports and relocations remain unchanged. Two CPUID sites at `0x29CB0` and `0x29CC4` remain unchanged; their presence alone does not prove they execute without a guard on the 386. Patched SHA-256: `775bdec30f7468b72f0a4e05ec062f82b46412a6f51509a2ba6f9ef01c8d7b0d`. This exact SE binary was audited independently; Me offsets/binaries are not transplanted.

## Registration and package recovery

The 13,312-byte, 386-compatible `REGFIX.EXE` registers twelve installed COM components, including MSXML and MSJAVA, and then repeats these exact SE distribution commands through `JavaPkgMgr_Install`:

- MSJAVA16.INF: `C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,26`
- AXA.INF: `C:\WINDOWS\SYSTEM\dajava.cab,0,4,10,0610,0,14`
- IEFILES.INF: `C:\WINDOWS\SYSTEM\iejava.cab,0,0,0,0,0,10`

The package callback is void; its return register is not interpreted as an HRESULT. The helper checks nonempty REG_SZ Path values for four `com\ms\xml` package namespaces (`dso`, `om`, `parser`, `util`) two `com\ms\dxmedia` namespaces (root and `rawcom`) and `com\ms\ie`. It records DLL load/export/HRESULT and package stages in `C:\REGFIX.BIN` and clears its WIN.INI startup entry only if all registration and namespace checks succeed. Explorer remains the shell. Forty-six modeled success/failure cases passed. The combined helper ran in the original guest: all twelve registrations returned S_OK; Java package recovery remains pending after restoring the missing sources. SHA-256: `ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5`.

## Application and scope

Close the emulator before any disk write. The actual application checkpoint was taken at the interrupted final-Setup OLEDB32 fault. The startup installer requires an empty existing WIN.INI run entry, an exact helper hash, exclusive disk access and a full verified disk backup. DLL installers require exact audited original/candidate hashes, exclusive access, complete file backups and exact readback. Then apply the separately audited SYSDM CPU-name change, restart and read actual guest results. No fixed processor string, product key, owner or organization is supplied by this repair. The runtime changes are additional to the earlier SE installer/CPU-name patch; they do not alter FE/Me instruction totals.

## Complete SE ISO revision 3

`Windows 98 SE - 386 complete patch v3.iso` includes all nine runtime DLLs, SYSDM in its original continued CAB chain, W98SETUP CPU gating and an interactive boot floppy with blank name/organization fields and no key. Nine CABs are replaced; original CFFILE tables, member offsets, sizes, folder indices, split markers, cabinet links and unmodified compressed streams are retained. Seven complete folder chains are recompressed as MSZIP. Host Microsoft FDI verified all member instances in the nine modified CABs, including 523 unchanged member instances. ISO9660 and Joliet comparisons verified all 3,533 original file payloads in each namespace against the original or exact replacement.

The FIX386 folder additionally contains three original Java package CABs, the tested registration helper and an optional REPAIR.INF. The INF copies the sources and schedules registration on reboot, for interrupted installations in C:\WINDOWS with an empty WIN.INI run field. It is included as a recovery tool, not automatically installed by fresh Setup; INF deployment remains untested. Direct corrected CAB installation is the default path.

SHA-256: `94648023328a565ccf221191313740d13a5dc803225ad3fa41273a026cf8a459`. DOS extraction with original SE EXTRACT.EXE on the 386 verified all thirteen target/package files exactly. A complete fresh Setup installation from this ISO has not been tested. Native NTKERN dispatch and end-to-end Java recovery remain unverified. Earlier media and original source are preserved.

The entry-range inventory independently disassembles the exact originals. Runtime patches have 25 entry sites, intersecting 54 original instruction positions; 52 original encodings differ at those positions. Including two SYSDM JE changes and one W98SETUP TEST change gives 28 sites, 57 positions and 55 changed original encodings. Partially overwritten instructions are included; displaced instructions count as changed at the old address even when their behavior is retained in a trampoline. Added helper/trampoline instructions and PE metadata changes are excluded. These counts are distinct from the 25 incompatible opcode instances.

After DOS testing, the optional recovery INF was updated to use CopyFiles flag 32 for nested CAB sources, matching the original SE XML package INF. The final ISO has different directory/volume metadata and that INF payload; all tested CAB extents and hashes in ISO9660/Joliet and the boot image were independently verified unchanged. The DOS report retains both the tested pre-INF ISO hash and final ISO hash with explicit CAB bindings. This metadata/tool update is not another CPU patch or a repeated full installation.
