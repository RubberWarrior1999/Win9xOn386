# Windows Me patches for an Am386DX

Windows Me 4.90.3000 reached the normal desktop on an emulated Am386DX at 40 MHz with 32 MB RAM, and returned to the desktop after an observed restart. Achieving this required the installer gate patch, fourteen runtime binary patch stages, recovery and startup changes, and repair of interrupted COM and Java registration. The original installation disk and media were preserved.

The historical record below covers work through 5 October 2026; the 6 October update documents real CPU detection, automatic naming and revised ISO copies. The CPU configuration remains `am386dx`, 40,000,000 Hz, dynamic recompilation disabled, ASUS ISA-386C, configured 387 and ISA VGA. Initial work used 86Box 5.2 build 8000; the final diagnostic copy uses 86Box 7.0 development build 10294. Product keys are omitted.

## Historical instruction counts through 5 October 2026

Four different counts describe different aspects of the patch:

- **72 incompatible static instruction instances** were replaced or bypassed: **41 CMPXCHG, 16 XADD and 15 BSWAP**. One CMPXCHG instance in MSJAVA is preventive. The other 71 belong to component patches developed after captured CPU faults; not every additional instance in each component was individually observed faulting.
- **73 runtime entry patch sites** include those 72 replacements or bypasses and the one MSOERT2 relocation block. The installer adds one site, for **74 sites** overall.
- **155 original instruction encodings actually differ at runtime entries**; with the installer, **156 original instructions have at least one encoding byte changed**. This includes compatible instructions overwritten while adding redirects, not just the incompatible target opcodes.
- **157 original instruction positions intersect the runtime entry write ranges**. Including the installer's TEST operand change gives **158 original instruction positions**. Two initial MOV instructions in the rewritten MSJAVA routine retain identical bytes, explaining the difference from 156. This count includes prologues and neighboring instructions displaced to make room for a jump, and includes partially overwritten instructions. It is not 158 incompatible opcodes.

These are static counts of the final recorded patches, not dynamic executions or total instructions in Windows. `LOCK` is an instruction prefix, not another instruction. Some bypassed opcodes remain physically present in the old function body but are no longer reached through its patched entry.

Separating prefix forms, the 72 targets are 5 unprefixed CMPXCHG, 36 LOCK CMPXCHG, 4 unprefixed XADD, 12 LOCK XADD and 15 BSWAP EAX. These figures are a breakdown of the same 72 instances, not additional targets.

The 158 count excludes newly added trampoline and bridge instructions, REGFIX code, the recovery MBR, data strings, PE/LE headers and relocation records. There is no meaningful single count that adds those different categories together. [instruction-inventory.json](instruction-inventory.json) defines the counting rules; [instruction-sites.csv](instruction-sites.csv) lists every entry region and its original assembly.

## Installer media and exact gate change

The source is `Windows Me (101 - Retail Full).iso`, SHA256 `147316e775bb7f9394f8847fced5a082920278a9244d8fa124010eff20a7783a`. It has no El Torito boot catalog. A prepared DOS startup floppy with CD-ROM support was therefore used; the original boot test reported Windows 98 DOS 7.1, version 4.10.2222, and CD-ROM drive R:.

The Me setup binary is `WIN9X/W9XSETUP.BIN`. The early family gate occurs before option parsing, despite displaying a message saying that the processor is not at least 150 MHz. On this path it tests CPU family flags, not a measured 150 MHz result. `/NM` only reaches the later optional check.

| Item | Value |
| --- | --- |
| Original instruction start in W9XSETUP.BIN | `0x341F` |
| Operand byte changed | `0x3423` |
| Byte offset in the ISO | `0x9882C23` |
| Change | `06` to `02` |
| Instructions modified | 1 TEST |
| Changed ISO bytes | 1 |
| Patched ISO SHA256 | `d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e` |

```asm
; Original: F6 06 C6 5C 06 0F 85 C0 01
test byte ptr [5CC6h], 06h
jne rejection

; Patched: F6 06 C6 5C 02 0F 85 C0 01
test byte ptr [5CC6h], 02h
jne rejection
```

The mask continues rejecting CPU286, permits CPU386 and leaves the branch unchanged. Eight original/patched flag tests passed. A full ISO comparison verified one changed byte and preservation of the source ISO. The later `/NM` flag write at `0x3849` and guard at `0x3435` were analysed, not patched.

The recorded setup command is:

```text
R:\WIN9X\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

The response file initially had no key; the second fresh attempt incorporated the user-supplied key locally. The compact installation was selected. The prepared floppy is auxiliary DOS media; the installed Windows files come from the Me CD.

## Initial copy failure and recovery

The first fresh installation, `install-386-v1`, reached Copying files at 10%. CPU samples identified SETUPX.DLL's CRC calculation, using data from `WIN_21.CAB` around CAB offset `0x730000`. The shift helper was executing with changing indices. Slow progress and absence of disk writes did not establish a hang, and the CRC routine was not patched.

A later spontaneous restart left an Invalid system disk message because Setup had written a partition boot sector before installing a populated IO.SYS. The recovery MBR originally relied on the changed partition boot sector. It was revised to boot the DOS floppy until root IO.SYS exists with data, then boot the HDD. The recovery code is 171 bytes; the partition table was preserved. Two execution tests verified the floppy and HDD paths. The earlier spontaneous restart's exact cause was not identified.

The v1 disk was retained. `install-386-v2` was a new FAT16 disk with the revised recovery MBR, the same CPU and the same patched ISO. It passed the product key step and progressed through copying. This rules out an unconditional rejection of that key in the second configuration; it does not explain the first disk's restart.

## Runtime patch stages and counts

RVA means address relative to the PE module base; VMM and NTKERN locations below are LE object offsets, not PE RVAs. The table counts entry regions, incompatible instances and original instruction encodings that actually change at entries. The API and semantic case column is a sum of recorded final patch test cases, not a count of emulator boot attempts.

| Stage | Sites | CMPXCHG | XADD | BSWAP | Changed encodings | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| VMM | 1 | 1 | 0 | 0 | 2 | 832 |
| NTKERN helpers | 5 | 2 | 3 | 0 | 8 | 4160 |
| NTKERN inline | 5 | 5 | 0 | 0 | 10 | 4160 |
| KERNEL32 | 4 | 1 | 3 | 0 | 4 | — |
| SHLWAPI | 1 | 1 | 0 | 0 | 3 | 832 |
| TCPIP BSWAP | 15 | 0 | 0 | 15 | 36 | 8400 |
| TCPIP XADD | 9 | 0 | 9 | 0 | 18 | 3600 |
| MSXML | 2 | 1 | 1 | 0 | 4 | 1304 |
| MSDART32 | 2 | 2 | 0 | 0 | 4 | 6656 |
| ODBC32 | 14 | 14 | 0 | 0 | 28 | 14336 |
| SQLOLEDB | 1 | 1 | 0 | 0 | 4 | 832 |
| MTXDM | 12 | 12 | 0 | 0 | 24 | 12288 |
| MSJAVA | 1 | 1 | 0 | 0 | 4 | 8256 |
| MSOERT2 | 1 | 0 | 0 | 0 | 6 | 8624 |
| **Total runtime** | **73** | **41** | **16** | **15** | **155** | **74280** |

### VMM and NTKERN inside VMM32.VXD

The first installed boot repeatedly returned to BIOS. Saved fault state placed EIP at `C022D064`, where VMM executed `CMPXCHG [ECX],EDX`. The combined VMM32 container was inspected as W3/W4 with embedded LE drivers; interpreting the whole file as linear DOS code would not provide valid evidence.

VMM object 18, offset `1D70`, was redirected to a stub at `5E30`. The stub compares memory, stores on equality and returns the old value on mismatch. It uses PUSHFD/CLI and restores IF and the arithmetic flags. This atomicity method assumes the single emulated CPU; it is not a multiprocessor implementation.

The next fault was NTKERN `LOCK XADD [ECX],EAX` at `C002DBA5`. Five helpers were redirected: exchange_spin at object offset `EE1C`, decrement `EE25`, increment `EE30`, compare_exchange `EE40`, and exchange_add `EE81`. These cover two CMPXCHG and three XADD instances. Replacement stubs use 386 loads, stores, ADD/CMP and interruption control, preserving tested registers, stack, memory and flags.

A further NTKERN fault at `C002A96E` identified inline `LOCK CMPXCHG [EDX],ECX`. Five instances at `BB87`, `BBB8`, `BBFE`, `BC2E` and `BD7B` were replaced. Each nine byte entry region contains CMPXCHG plus MOV EAX,0; the subsequent JNE/INC decisions remain in place, with their flags preserved.

The W3 patch artifacts were repacked to W4 and unpacked again to check exact container equality. VMM32's on-disk size grew from 1,044,352 to 1,121,141 bytes after the first repack, then to 1,121,266 and finally 1,121,357 bytes. Much of the first growth reflects container packing, not an equal amount of new machine code. The first FAT write needed nine additional clusters; later stages reused the allocation.

### KERNEL32 and SHLWAPI

Msgsrv32 reported a KERNEL32 error during hardware finalisation. The captured illegal instruction was XADD at `BFF6431F`. Four existing atomic paths were redirected to KERNEL32's already present NTKERN/VxD fallbacks, rather than using CLI in user mode:

| Operation | Site RVA | New bytes | Fallback RVA |
| --- | --- | --- | --- |
| Increment | `431F` | `EB 05` | `4326` |
| Decrement | `4346` | `EB 05` | `434D` |
| Compare exchange | `4383` | `EB 04` | `4389` |
| Exchange add | `43B0` | `EB 04` | `43B6` |

Exactly eight bytes changed. Three XADD and one CMPXCHG are bypassed. This stage has byte/target verification and guest boot evidence; it has no separately recorded standalone semantic case count.

ScanDisk then failed in SHLWAPI at `631972B1`, a LOCK CMPXCHG. The helper entry at RVA `172A5` was redirected to a 168 byte area at `46358`, including code, padding and API name strings. It resolves KERNEL32.InterlockedCompareExchange through existing imports. The API contract preserves return value, memory, nonvolatile registers and stdcall stack; it does not require preserving caller-volatile registers or arithmetic flags. ScanDisk subsequently completed.

### TCPIP.SYS

A protection error at `C29BED2F` mapped to TCPIP RVA `13DAF`, BSWAP EAX. All fifteen identified BSWAP EAX instances in that component were replaced with:

```asm
pushfd
xchg al,ah
rol eax,16
xchg al,ah
popfd
; Execute displaced original instruction(s), then jump back.
```

The flags are restored because BSWAP does not modify them. Complete neighboring instructions were displaced into each trampoline. The original 224,912 byte file grew to 225,216 bytes. The final .reloc section was extended, made executable and retained in memory; its original relocation directory stayed intact in this first stage.

The next protection error, `C29D55E0`, was TCPIP RVA `2A660`, LOCK XADD. Nine instances were replaced by protected 386 load/add/old-value code that restores IF and arithmetic flags and repeats displaced instructions. The final file is 225,632 bytes. The last site's absolute PUSH operand relocation moved from RVA `2A665` to `37146`; a 12 byte relocation block was added in available padding. The active stack is preserved, while temporary scratch space below ESP is excluded from the semantic comparison. The final TCPIP case count is 8,400 plus 3,600, or 12,000.

### MSXML and the data access components

MSXML's original C000001D at `77BED602` was CMPXCHG. A recursive MSVCRT40 exception filter produced secondary stack overflow/KERNEL32 symptoms. Two helpers, RVA `D5F6` and `D608`, were redirected to KERNEL32.InterlockedCompareExchange and InterlockedExchangeAdd, respectively. Their added areas are 168 and 164 bytes, including strings and padding. Only the API contract is promised for volatile registers and flags.

MSDART32 failed at `79CD18A3`. Two six byte regions at RVA `18A3` and `1EF2` contain LOCK CMPXCHG followed by TEST/CMP. Bridges preserve registers and repeat those trailing operations so later branches receive the correct flags. The file size remains 24,848 bytes.

ODBC32 failed at `1F7D385D`. Fourteen LOCK CMPXCHG instances call a common API bridge and reconstruct the original CMPXCHG flags. RVA `2D325` required special treatment: a following MOV was also a short branch target, so the entry was moved back to `2D322`, relocating the preceding MOV EDX,[EBP-8]. The branch target and its absolute MOV relocation remain in place. Added .text content occupies 346 bytes, including code and data; no new imports or changed relocation directory are needed.

SQLOLEDB failed at `75371D2B`. Its helper entry RVA `1D1E` was redirected to a bridge at `6459A`, using the same InterlockedCompareExchange API approach as SHLWAPI. The occupied area is 168 bytes; imports, relocations and file size remain unchanged.

MTXDM failed at `69A25E1D`. Twelve six byte regions, each LOCK CMPXCHG followed by TEST/CMP, were redirected through a helper at `6D16` and trampolines beginning at `A64C`. .text and .reloc virtual extents were extended into existing zero padding; .reloc was kept executable and resident. The file size is still 33,040 bytes and its relocation directory is unchanged.

### Preventive MSJAVA change

One 18 byte exchange routine at RVA `1860` used a CMPXCHG retry loop. It was replaced with memory XCHG, which is atomic on the 386, with final flags reconstructed by CMP EAX,EAX:

```asm
; Original
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,[ecx]
retry: cmpxchg [ecx],edx
jne retry
ret 8

; Replacement
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,edx
xchg [ecx],eax
cmp eax,eax
ret 8
nop
```

All 8,256 recorded cases pass. Imports, exports, relocations, file size and CPUID sites are unchanged. This patch is **preventive**: the inspected 386 dispatch selects an existing compatible path, so this routine was not established as the cause of the previous gray screen.

### MSOERT2 relocation and successful desktop

After COM/Java repair, Explorer and then Rundll32 independently showed C0000005 in MSOERT2 at `78A24FFC`, RVA `4FFC`, during DLL_PROCESS_DETACH. The faulting five byte MOV crosses a 4 KiB instruction page boundary. The exception records report a read from FFFFFFFF although the decoded absolute operand addresses data in the module.

The workaround relocates the six instruction, 26 byte block from `4FEF` to `E0A0`, preserving both MOV operations, CMP operations and JNE destinations, then jumps back to `5009`. The original site receives JMP plus NOP padding. The two HIGHLOW relocations at `4FF0` and `4FFD` move to `E0A1` and `E0AE`. A relocation block and section virtual sizes are updated; the file remains 90,112 bytes, with unchanged imports and exports.

8,624 register/flag/control-flow comparisons, including a different load base, passed. A first generated variant needed correction of the .reloc section's virtual size; the installed final hash is listed in the appendix. The page-boundary explanation remains a hypothesis about the emulation/loading path, not a proven internal 86Box defect. The patch avoids the boundary while preserving the operation; it does not skip cleanup or invent a read result.

The first patched normal boot reached the complete desktop and System Properties, which showed Me 4.90.3000 and 32 MB. A later observed desktop → Me splash → Explorer → desktop transition verified a restart. No MSOERT2 error dialog was observed in either patched desktop session.

## Startup changes and registration repair

The supporting changes below are separate from the 72 incompatible opcode instances.

1. Configure MSDOS.SYS in the diagnostic copy for automatic normal boot: BootMenu=1, BootMenuDefault=1, BootMenuDelay=3, BootWarn=0, BootSafe=0. Preserve file attributes and size, and retain the prior file. Safe mode had reached graphics, but Setup required normal mode for device detection.
2. Observe Setup completing hardware/settings and WMI import. The recorded WMI import took 332.740 guest seconds and created a 2,146,275 byte repository. WMI warning codes do not establish functional failure without a query test; WMI is not comprehensively validated.
3. Investigate SFP catalogue trust messages. Change the diagnostic guest's RTC to 2000-06-15 12:00 with time synchronisation disabled, retaining disk, NVR and configuration backups. File timestamps confirm the guest date. This is an experimental date adjustment; a date-related trust root cause was not proved and the certificates were not patched.
4. Identify interrupted `xmldso4.cab` installation from the current PDB/command line. Restore its JavaPkgMgr_Install task as `386XMLRetry` in RunOnceEx\910 alongside the retained DAJAVA task. The structured CREG edit used the existing 654 byte allocation; the restored record uses 276 bytes. Other live keys and values, file size and FAT allocation were verified unchanged.
5. Build REGFIX.EXE to repeat interrupted DLL registrations and record their stages/results in REGFIX.BIN. Earlier versions ran from WIN.INI run, which is too late to repair classes before RunOnceEx.
6. After DAJAVA reported Class not registered, temporarily use `SYSTEM.INI shell=C:\REGFIX.EXE`. Register six DLLs: MSXML, MSADO15, MSDASQL, SQLOLEDB, MSORCL32 and MSJAVA. Only after all return S_OK, install XMLDSO4 and DAJAVA in sequence.
7. The first shell repair loaded five DLLs successfully but MSDASQL returned load error 1157. Its sibling dependency MSDATL2.DLL existed. Change the helper to `LoadLibraryExA(absolute_path, NULL, LOAD_WITH_ALTERED_SEARCH_PATH)` with flag 8 so dependencies are searched relative to the loaded DLL. No missing DLL had to be replaced.
8. Verify actual guest checkpoints: all six DllRegisterServer calls returned S_OK; both Java namespace validations returned zero; COMPLETE stage 9 returned zero. JavaPkgMgr_Install's return is not interpreted as an HRESULT. Its result is validated by registry paths and real package contents.
9. Verify four XML namespaces and two DirectAnimation namespaces. XML package `PBVNHZBZ.ZIP` contains 48 entries and is 155,995 bytes; DirectAnimation package `U331VRFJ.ZIP` contains 169 entries and is 558,142 bytes. CRC checks passed. The namespace class checks cover dso, om, parser, util, dxmedia and rawcom.
10. Restore `SYSTEM.INI shell=Explorer.exe`, clear WIN.INI run, and launch Explorer. The final helper remains on disk but is not configured to run at startup. Its PE size is 13,312 bytes and code size 2,467 bytes. Fifteen final flow tests cover success, absent DLL/export, failed HRESULT/OLE initialisation, missing namespace and log failures.

COM/package verification does not establish full functionality of every Java applet or data access provider. Gray screens were investigated with CPU/PDB samples; grpconv.exe, dlimport.exe, Rundll32 wmp.inf and setupx ols.inf demonstrated continued first-session work rather than proving a static hang. Synthetic guest input was unreliable; native 86Box controls and the user's physical input were used when available. No emulator CPU instruction implementation was modified.

## Attempt counts and revisions

| Measure | Recorded count |
| --- | --- |
| Fresh Me installation lineages | 2, v1 and v2 |
| Additional named boot/setup test VMs | 3, not fresh completed installations |
| Installer binary patch stages | 1 |
| Runtime binary patch stages | 14 |
| Preserved named boot trace sets | 15 |
| Distinct preserved REGFIX executable hashes | 5 |
| MSOERT2 errors reproduced before its patch | 2, Explorer and Rundll32 |
| Patched desktop observations | 2, including return after restart |

These measures must not be added to obtain a fictitious number of attempts. A trace directory can contain many samples; some trace files were reused; some manual resets have no separate record. The **exact total of all boot/restart attempts is unknown**. The two fresh installation lineages are verifiable, and the copied 7.0 diagnostic machine continues v2.

The runtime manifests record **74,280 semantic/API comparison cases**, plus eight installer branch cases. These are final recorded suite sizes, not cumulative reruns or a formal proof of all concurrency/fault behavior. KERNEL32 has direct patch verification and real boot evidence instead of a separate suite count. MSJAVA compares against the intended exchange contract; user mode API bridges compare against API contracts, while inline/kernel changes test stronger register/flag preservation.

## Applying the recorded stages

The artifact generators are the fourteen `patch_*.py` scripts listed in the inventory. They use exact byte assertions, PE/LE mapping, Capstone, Keystone and Unicorn. Their local paths and intermediate W3 files make them experiment scripts rather than universal patches.

The sequence is installer → VMM → NTKERN helpers → NTKERN inline → KERNEL32 → SHLWAPI → TCPIP BSWAP → TCPIP XADD → MSXML → MSDART32 → ODBC32 → SQLOLEDB → MTXDM → MSJAVA → MSOERT2. Registration repairs occurred between component stages and before the MSOERT2 workaround. This is the recorded dependency order, not a claim that applying every stage to arbitrary Me media is safe or sufficient.

Guest disk writes were made only with the target VM stopped. The FAT16 writers verified original bytes, allocation, new hashes and readback, with full disk backups for the recorded repair stages and preserved original files. TCPIP's first and second outputs are sequential versions; install the final combined version, not one over the other in reverse order. VMM32 similarly incorporates all three kernel stages.

Some installer scripts bind to an old process ID or refuse to overwrite an existing backup/output. Do not blindly rerun them on a current running VM. Match the source hashes and intermediate inputs, adapt paths/guards to a fresh stopped copy, regenerate, verify and read back. [audit_counts.py](audit_counts.py) only reads archived evidence and writes documentation inventory; it does not apply a patch.

## Final validation and limits

The recorded file integrity check verified eleven modified Windows files plus the retained REGFIX helper. Normal desktop and return after restart were visually verified with the CPU still configured as Am386DX. A 120 second RAM watch took 128 samples; a later 180 second watch took 210 samples. Neither found an MSOERT2 candidate. Other candidate memory patterns were not treated as proof of unhandled failures; absence in a sampled scan is not a guarantee of no internal exception.

Application, network, full Java/WMI and peripheral compatibility remain partly untested. The preventive MSJAVA modification and the MSOERT2 page-boundary hypothesis are explicitly distinguished from captured incompatible-instruction faults. The missing processor label in System Properties was investigated separately: both guests' CentralProcessor\0 keys contained only Update Status in the read snapshot, and both SYSDM binaries contain the text 80386. At that historical checkpoint SYSDM.CPL and the CPU label had not been patched. The 6 October update below supersedes that naming status.

## Historical installed file hashes through 5 October 2026

| File | SHA256 |
| --- | --- |
| `WINDOWS\SYSTEM\VMM32.VXD` | `e50edfe9aa1a3db9fd230ebccd0883e79d0ea36817353ef71551439c50796fca` |
| `WINDOWS\SYSTEM\KERNEL32.DLL` | `ac9bf4fc4f6d03e1ccc1f0a9293b3e5d196aa9d8bad825629ab533f65e804a25` |
| `WINDOWS\SYSTEM\SHLWAPI.DLL` | `f6434825e55789373c9840bee59337ea5b9f24a7964f04d39f55f2d8dacae6f4` |
| `WINDOWS\SYSTEM32\DRIVERS\TCPIP.SYS` | `8f63dccd0a57aed5301c6b6924cdf850cc6d1c5ddfa4322c0c6510c55e9279fe` |
| `WINDOWS\SYSTEM\MSXML.DLL` | `fb499b2cd497bbdb1ccbb6a3267d11c76e4f4c27fd560657e51358862a5767ca` |
| `WINDOWS\SYSTEM\MSDART32.DLL` | `652f7832c6a54a9ab0c25cdd7bc2f67afdd9094a9140e46509c117a102c3ed63` |
| `WINDOWS\SYSTEM\ODBC32.DLL` | `fa2b176b3c438a59eed8e95c2a8cc31412c2fb47ef769969084727d5af460dfe` |
| `PROGRA~1\COMMON~1\SYSTEM\OLEDB~1\SQLOLEDB.DLL` | `b60c72fb3a58600be2f2eefbaf2a91bfebfa4a224c40414628c3e0c2824e51c8` |
| `WINDOWS\SYSTEM\MTXDM.DLL` | `6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71` |
| `WINDOWS\SYSTEM\MSJAVA.DLL` | `bba37b68a307e3394b1d16c2934da75e37791daca1e0c2bbea24f102c3d7e266` |
| `WINDOWS\SYSTEM\MSOERT2.DLL` | `56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979` |
| `REGFIX.EXE` | `2431e244f57f650e94b358f34697621af056c415305d60cfc80d5bfb49a3c87e` |

## Evidence and rollback

- [Instruction inventory](instruction-inventory.json), [all entry sites](instruction-sites.csv), [attempt ledger](attempt-ledger.json), and [source hashes](source-evidence-sha256.json).
- [Installer manifest](../winme-386-audit/reports/installer-patch.json).
- [Runtime manifests](../winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch).
- [Actual COM registration results](../winme-386-audit/reports/install-386-v2/boot-failure/registration-repair70/registration-results.json).
- [Actual Java package verification](../winme-386-audit/reports/install-386-v2/boot-failure/java-verification70/verification.json).
- [Final boot validation](../winme-386-audit/reports/install-386-v2/boot-failure/last-boot-validation.json).
- [GetWinFlags reference implementation](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/krnl386.exe16.spec), [DllRegisterServer contract](https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver), [LoadLibraryExA search flags](https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa).

The original `winme-386-audit/vm/install-386-v2/disk.img` was retained, with recorded SHA256 `8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27`. The diagnostic copy is `vm70/Me - 386 - boot diagnosis/disk.img`. Its backup set includes before-runtime, before-NTKERN, before-inline, before-TCPIP, before-TCPIP-atomics, before-MSDART, before-ODBC, before-SQLOLEDB, before-MTXDM, before-RTC, before-XML-task-restore, before-MSJAVA, before-registration-shell/search-path and before-MSOERT2 images, plus `disk-after-com-java-success.img`. Per-stage manifests retain the exact backup names.

For rollback, stop the target VM and restore the corresponding full disk backup and, for the RTC experiment, its NVR/configuration pair. A full disk restore also restores the older installation state. Restoring only one DLL can leave newer registration/startup state in place, so it is not equivalent to restoring the recorded checkpoint.

## Original assembly at every entry patch site

The following appendix is generated from original archived bytes or original bytes explicitly retained in manifests. A trailing asterisk marks an instruction whose encoding is only partly covered by the entry write. Its remaining old bytes are bypassed by the new jump. Stub code, data and relocation edits are described above and in their generators.

| Stage | Location | Entry bytes | Original assembly |
| --- | --- | --- | --- |
| VMM | `0x1d70` | 5 | `mov ecx, dword ptr [esp + 4]; mov edx, dword ptr [esp + 8] *` |
| NTKERN helpers | `0xee1c` | 5 | `mov eax, dword ptr [ecx]; lock cmpxchg dword ptr [ecx], edx *` |
| NTKERN helpers | `0xee25` | 5 | `mov eax, 0xffffffff` |
| NTKERN helpers | `0xee30` | 5 | `mov eax, 1` |
| NTKERN helpers | `0xee40` | 5 | `mov eax, dword ptr [esp + 4]; cmpxchg dword ptr [ecx], edx *` |
| NTKERN helpers | `0xee81` | 5 | `mov eax, edx; lock xadd dword ptr [ecx], eax *` |
| NTKERN inline | `0xbb87` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbbb8` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbbfe` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbc2e` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbd7b` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| KERNEL32 | `0x431f` | 2 | `xadd dword ptr [ecx], eax *` |
| KERNEL32 | `0x4346` | 2 | `xadd dword ptr [ecx], eax *` |
| KERNEL32 | `0x4383` | 2 | `cmpxchg dword ptr [ecx], edx *` |
| KERNEL32 | `0x43b0` | 2 | `xadd dword ptr [ecx], eax *` |
| SHLWAPI | `0x172a5` | 5 | `push ebp; mov ebp, esp; mov ecx, dword ptr [ebp + 8] *` |
| TCPIP BSWAP | `0x13023` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x13755` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x139ec` | 7 | `bswap eax; mov ebx, eax; mov eax, dword ptr [ebp + 8]` |
| TCPIP BSWAP | `0x139f3` | 7 | `bswap eax; cmp eax, edi; mov dword ptr [ebp + 8], edi` |
| TCPIP BSWAP | `0x13b36` | 6 | `bswap eax; mov edx, dword ptr [ecx]; xor edi, edi` |
| TCPIP BSWAP | `0x13bc0` | 5 | `bswap eax; mov dword ptr [ebp - 0x14], eax` |
| TCPIP BSWAP | `0x13d45` | 5 | `bswap eax; lea edx, [ebp - 4]` |
| TCPIP BSWAP | `0x13daf` | 6 | `bswap eax; and dword ptr [ebp - 0x4c], 0` |
| TCPIP BSWAP | `0x13e31` | 6 | `bswap eax; and dword ptr [ebp - 0x4c], 0` |
| TCPIP BSWAP | `0x13ea9` | 5 | `bswap eax; push 0x20; pop ecx` |
| TCPIP BSWAP | `0x13ecb` | 7 | `bswap eax; mov edx, eax; mov dword ptr [ebp - 4], esi` |
| TCPIP BSWAP | `0x13ed8` | 5 | `bswap eax; lea ecx, [ebp + 0x14]` |
| TCPIP BSWAP | `0x1b3c1` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x1b57d` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x1b70d` | 6 | `bswap eax; mov edx, dword ptr [ecx]; xor edi, edi` |
| TCPIP XADD | `0x2999` | 7 | `lock xadd dword ptr [ecx], eax; cmp eax, 1` |
| TCPIP XADD | `0xf700` | 6 | `lock xadd dword ptr [ecx], eax; xor ecx, ecx` |
| TCPIP XADD | `0xf787` | 9 | `lock xadd dword ptr [ecx], eax; mov eax, 0x2bf7` |
| TCPIP XADD | `0xfb2c` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0xfc71` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x100c0` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x104e3` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x1c047` | 7 | `lock xadd dword ptr [ecx], eax; mov dword ptr [edi + 0x28], eax` |
| TCPIP XADD | `0x2a660` | 9 | `lock xadd dword ptr [ecx], eax; push 0x3f31c` |
| MSXML | `0xd5f6` | 5 | `mov ecx, dword ptr [esp + 4]; mov edx, dword ptr [esp + 8] *` |
| MSXML | `0xd608` | 5 | `mov ecx, dword ptr [esp + 4]; mov eax, dword ptr [esp + 8] *` |
| MSDART32 | `0x18a3` | 6 | `lock cmpxchg dword ptr [esi], ecx; test eax, eax` |
| MSDART32 | `0x1ef2` | 6 | `lock cmpxchg dword ptr [esi], ecx; cmp eax, edx` |
| ODBC32 | `0x222e` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| ODBC32 | `0x2296` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| ODBC32 | `0x385d` | 5 | `lock cmpxchg dword ptr [esi], ecx; pop esi` |
| ODBC32 | `0x1ae26` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, ebx` |
| ODBC32 | `0x2d0b6` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| ODBC32 | `0x2d322` | 7 | `mov edx, dword ptr [ebp - 8]; lock cmpxchg dword ptr [ecx], edx` |
| ODBC32 | `0x2d3ce` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| ODBC32 | `0x2d498` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d53c` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d598` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d61b` | 7 | `lock cmpxchg dword ptr [ecx], edx; cmp dword ptr [ebp - 4], eax` |
| ODBC32 | `0x2d661` | 7 | `lock cmpxchg dword ptr [ecx], edx; cmp dword ptr [ebp - 4], eax` |
| ODBC32 | `0x2d735` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| ODBC32 | `0x2d79a` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| SQLOLEDB | `0x1d1e` | 5 | `push ebp; mov ebp, esp; push esi; mov esi, dword ptr [ebp + 8] *` |
| MTXDM | `0x5d5b` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5dbe` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5e1d` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MTXDM | `0x5e61` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5eba` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, esi` |
| MTXDM | `0x5ee2` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5f01` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5f4f` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| MTXDM | `0x5f90` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| MTXDM | `0x5faf` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| MTXDM | `0x6026` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MTXDM | `0x6073` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MSJAVA | `0x1860` | 18 | `mov ecx, dword ptr [esp + 4] [unchanged]; mov edx, dword ptr [esp + 8] [unchanged]; mov eax, dword ptr [ecx]; cmpxchg dword ptr [ecx], edx; jne 0x186a; ret 8` |
| MSOERT2 | `0x4fef` | 26 | `mov eax, dword ptr [0x78a2f480]; cmp eax, edi; jne 0xb4e8; mov eax, dword ptr [0x78a2f484]; cmp eax, edi; jne 0xb4f6` |

## Update — 6 October 2026: real family detection and automatic CPU name

Two additional binary changes repair the CPU family and System Properties naming. Both were applied to the existing Me guest; System Properties was observed displaying **80386 and 32 MB RAM**. The new ISO includes the corresponding source-file changes. It adds neither a fixed registry label nor a fictitious CPUID/vendor result.

### Real AC-bit processor test in the DOS loader

Me's VMM32 DOS loader unconditionally executed `OR word ptr [0xF6],1` at file offset `0x107C`, setting its 486 feature flag even on the 386. It is replaced by `E8 51 BF 90 90`: a near CALL and two NOPs. The call reaches a **46-byte, 17-instruction** routine at file offset `0xCFD0`. The routine clears the old family flag, attempts to set EFLAGS.AC, reads it back, and sets the 486 flag only if the bit is writable. It preserves EAX, the stack and incoming flags. The existing CPUID probe is unchanged. No CMPXCHG, XADD or BSWAP is introduced.

The stub occupies checked zero padding above the initial downward-growing DOS stack. The MZ page count changes from 103 to 104 so that DOS loads the stub: loaded end `0xCE00` → `0xD000`. The file and protected-mode container keep their size and layout. The final near return is RET16, matching the call; an initial isolated development test had caught Keystone's RET32 encoding before installation.

This is **one modified original instruction/instance/site**, three replacement-site instructions and 17 newly added stub instructions. The binary differs in **44 bytes**, including the header field. Forty-five modeled AC/register/flag cases pass for 386 and 486. In the existing guest, one recorded post-AC boot reached the desktop; resident `GetWinFlags` changed from `0x1829` to `0x1825`, with WF_CPU386 set, WF_CPU486 clear and CPUID clear. Captured internal VMM flags also cleared the 486 bit. Evaluation of the actual installed KERNEL32 GetSystemInfo code using these captured flags returned dwProcessorType 386. That evaluation is isolated machine-code execution, not a new API call in the guest.

For the ISO, the same verified loader change was rebuilt against Setup's **464,878-byte base VMM32.VXD**, not the larger combined container from the installed machine. All 45 cases passed again. Bytes at and after `0xD000` remain identical to this setup source. The base container's SHA256 therefore differs from the installed container's hash.

### SYSDM automatic no-CPUID fallback

At NE segment 1 offset `0xF79`, file offset `0x2019`, `0F 84 ED 00` (JE `0x106A`, vendor check) becomes `0F 84 00 01` (JE `0x107D`, existing real-family fallback). GetWinFlags was already saved in the local variables. The fallback tests the 486 flag and selects the existing 80486 or 80386 string. This bypasses vendor-dependent naming only when CPUID is absent.

This is **one JE instruction, one instance/site and two operand bytes**, with zero added instructions. NE headers, relocations, resources and file size remain unchanged. SYSDM generates the normal registry `Identifier` itself; Windows still uses that generated cache for the General page. No installer writes a fixed 80386 value.

Fourteen actual CPU-name/General-page code cases plus two CPUID-present branch checks passed: **16 cases**. The patched no-CPUID cases cover missing vendor, AuthenticAMD, GenuineIntel and CyrixInstead, with both 386 and 486 flags. Full modern CPUID naming was not retested. See [Me-CPU-name-tests.json](Me-CPU-name-tests.json), [Me-media-AC-tests.json](Me-media-AC-tests.json) and the earlier [boot-verification.json](../386-cpu-identification-audit/me/ac-detection-patch/boot-verification.json).

| SHA256 item | Value |
| --- | --- |
| SYSDM.CPL before / antes | `53ae48ec56ffe55a0d1af41090e64e704ed725d0d26bd9704d7360df06d2ba8f` |
| SYSDM.CPL after / después | `0d2bf71cf89e8af42e65e6217bbc76b9d0ceaccd31a638e9c1c7a55953952e02` |
| Setup VMM32.VXD before / antes | `f5720b38b4aa0eb18d107784242b8f284de00a172570927547ce145b9a4966af` |
| Setup VMM32.VXD after / después | `d1328c74ceb28f049406f01761e520d5679da70a327d8da9e6520b82aee38dba` |
| Installed / instalado VMM32.VXD after / después | `5c01623cfe198ae6ee0dbaf5335e44765d2c5a661f799348487c9453c0b0ac6a` |

### Updated counts and remaining scope

Together the new changes modify **two original instruction instances at two sites**, add 17 stub instructions, and change **46 bytes in two uncompressed binaries**. Including this ISO's one-byte installer gate gives **47 binary bytes and three original instruction instances**. These figures exclude CAB/ISO metadata and compression changes.

Across the complete historical installed-system patch set, the entry-site count including the installer rises from 74 to **76**, actually changed original instruction encodings from 156 to **158**, and original instruction positions intersecting entry write ranges from 158 to **160**. Runtime binary stages rise from fourteen to **sixteen**. The 72 incompatible opcode targets remain **41 CMPXCHG + 16 XADD + 15 BSWAP**; these naming/detection fixes do not add incompatible-opcode replacements. New suite sizes are **45 + 16 = 61**; combined with the recorded historical 74,280 this is **74,341 cases**, plus eight installer cases. These are distinct recorded suite sizes, not cumulative reruns or boot counts.

**This ISO contains the installer gate, the base VMM32 AC test and the SYSDM name fix. It does not integrate the fourteen earlier runtime component repair stages or the COM/Java recovery changes.** Those stages remain necessary for the demonstrated installed 386 environment. A newly installed Me system still requires the separately documented runtime repairs; this ISO alone is not a verified complete 386 installation solution. Existing installed VMs are not changed by editing media.

MSINFO32 remains unresolved: MSINFO and HelpCtr processes started and the HCP association launch succeeded, but no information window was observed. Static absence of incompatible opcodes in the two EXEs does not prove all dependencies are compatible. The exception watch did not capture a new invalid-opcode fault for that attempt; this does not establish that no such fault is possible. The CPU-name improvement must not be described as an MSINFO32 fix.

### ISO integration and reproduction

The new ISO is a separate copy of the earlier experimental installer ISO. The existing early CPU gate change remains present; continue starting Setup with `/NM` using the DOS/CD-ROM startup environment described earlier. These source discs had no El Torito boot catalog, and this update does not add one.

The patch is inside the CAB member Setup extracts. It is not an added registry label or a loose demonstration file. The original cabinets use solid compression and belong to a cabinet chain. To preserve all of that data, `build_cabinets.py` inserts one independent MSZIP folder between the first and last folders and directs the selected file record to it. The original compressed streams, cabinet set ID/index and previous/next links stay byte-identical. Other file records still resolve to their original stream and offset. Microsoft `makecab.exe` creates the new MSZIP stream.

The replacement cabinets are appended to the ISO. ISO 9660 and Joliet directory records point to the new extents, and both volume-size fields are updated. A full byte comparison confirms that only these metadata fields change in the old area; the old CAB bytes remain there as unreferenced data. This explains why ISO size and changed-byte counts differ from the few changed bytes in the extracted binaries.

| Item | Value |
| --- | --- |
| Output ISO | `Windows Me - 386 automatic CPU detection.iso` |
| SHA256 | `19c2b697d7685b92cae71fa0a2926a070edf1dea328db4c987252e757bc8e1d3` |
| ISO bytes | 445,560,832 |
| Changed bytes in the old ISO area | 52 |

Reproduction uses [build_ac_media.py](../386-cpu-identification-audit/iso-update/build_ac_media.py), [build_cabinets.py](../386-cpu-identification-audit/iso-update/build_cabinets.py), [verify_cabinets.py](../386-cpu-identification-audit/iso-update/verify_cabinets.py), then [build_isos.py](../386-cpu-identification-audit/iso-update/build_isos.py). The first script is needed only for Me. These scripts use the existing audit files and dependency directories; they are not universal patchers. The ISO builder verifies the exact source hash and refuses to overwrite an existing output.

Across both systems, the native cabinet extractor reproduced all three patched members exactly and compared **570 other extracted files byte-for-byte**. Every original CFDATA stream was also compared directly. Both ISO directory trees resolve the replacements, and the early installer gate is still patched. See [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json) and [detection-improvement-inventory.json](detection-improvement-inventory.json).

There was one ISO preparation failure before any output write: Joliet directory names use different letter case. Resolving the observed Joliet paths fixed it, after which both copies were built successfully. These are packaging attempts, not installation attempts. **No new full installation or guest boot of these ISO copies has been performed.**

The cabinet structure reference is Microsoft's [MS-CAB specification](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).

## Media retention update — 6 October 2026

At the user's request, four older ISO copies and 26 older HDD images were deleted to reclaim space. Two ISO copies remain: the new automatic CPU-detection ISO for each OS. Two HDD images remain per OS: the current VM disk and the most recent backup. Boot floppies, binary patch artifacts, scripts, traces and documentation were retained.

Earlier statements that original media and disk backups were preserved describe their state when those experiments were performed. Those older complete images are no longer available locally. Rebuilding from the earlier ISO sources now requires restoring media with the recorded hashes. The historical verification results remain unchanged. See [media-cleanup.json](media-cleanup.json) for the exact retained/deleted paths and sizes.

## Copy compatibility audit — 6 October 2026

After SE Setup stopped at 79% with a missing SYSDM.CPL, both current FE/Me ISOs were audited. Their SYSDM members are complete files in one CAB. The existing CFFILE entry is redirected to the replacement stream; no extra file entry is appended and the member is not renamed. This differs from SE's split-file v1 packaging.

Microsoft's host Cabinet.dll FDICopy passed **12 extraction runs**: original/patched × single file/full target folder for FE SYSDM, Me SYSDM and Me VMM32. The patched folder runs compared **573 file instances**, including **570 unchanged members**. All requested files matched the expected hashes exactly. A host expand.exe test returned 0x80070032 for both originals and patched CABs; it was not treated as a patch failure. [Microsoft FDI API](https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fdicopy).

An isolated 86Box 7.0 DOS guest with AMD 80386DX 40 MHz then ran the original FE EXTRACT.EXE 1.00.603.0 (08/14/97) and Me EXTRACT.EXE 1.00.0610.0 (03/31/99). **All six original/patched extraction cases completed without an error marker**, and the full extracted hashes matched. This includes both automatic-family SYSDM files and Me's AC-patched media VMM32. Both ISO9660 and Joliet CAB payloads in the actual current ISOs were independently compared with the tested CABs; all six namespace checks passed. Whole ISO hashes are unchanged.

The audit did not reproduce the missing-SYSDM failure in FE or Me. Their current SYSDM binary patches remain suitable on the tested paths: FE changes two JE instructions/four bytes; Me changes one JE/two bytes. They use the existing GetWinFlags family result to select 80386 or 80486, and do not insert a fixed Identifier. The existing CPU-name tests remain 16 per system, including baseline and CPUID branch checks. No new CPU instructions were introduced by this audit.

This is direct legacy extraction validation, **not a fresh complete Setup installation**. Host FDI also extracts SE's failed v1 CAB members successfully, so extraction alone cannot prove that every Setup copy path will succeed or establish the precise SE failure cause. A full installation of each ISO remains the final confirmation.

No production ISO or installed FE/Me/SE disk was changed during this audit. An exploratory recompression generated an unused FE CAB candidate; a safety check rejected the simplistic Me variant because its target folder continues into the next CAB. That candidate was not integrated. The isolated test needed two boot attempts: its initial HDD boot dispatch was corrected before the successful DOS run. The diagnostic process was stopped after its DONE marker; existing Windows guests were left running.

Evidence: [audit summary](copy-compatibility-audit.json), [12 host FDI runs](Microsoft-FDI-extraction-tests.json), [six DOS/386 cases](DOS-386-extraction-tests.json), [DOS log](DOS-386-extraction-log.txt), and [source hashes](copy-audit-source-sha256.json).

## User name and organization — 6 October 2026

The current FE, SE v1/v2 and Me ISOs do not contain the test literals `386 Test` or `Org="Lab"` in ASCII or UTF-16LE. They have no MSBATCH.INF in the Setup source directory. The original sample at TOOLS/SYSREC/MSBATCH.INF on FE/SE is a recovery example outside that directory. SE's built-in El Torito floppy contains no MSBATCH and its AUTOEXEC does not reference one.

The defaults came from the external VM startup floppies: their MSBATCH.INF supplied Name="386 Test", Org="Lab" and Display=0. This was a test automation choice, not part of SYSDM or the ISO patch.

Three separate replacement startup images now use Name="", Org="", Display=1 and Express=0. They contain no supplied product key or computer-name prefill. Use the matching replacement floppy with the current ISO for a new installation. Its AUTOEXEC copies the blank answer file to C:\MSBATCH.INF before starting Setup with /NM /IS /IE. Source preparation scripts were also updated to permit user input rather than insert the test owner/organization. [Microsoft Resource Kit](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documents that Name/Org supply values and Display=0 skips the User Information page.

Original mounted floppies and already installed guest identity data were not changed. An installation that has already read the old answer file can retain those earlier values. The new images were checked by reading back their FAT files; live wizard presentation has not yet been tested. No CPU patch or ISO payload was changed.

Evidence: [ISO/old-floppy audit](setup-identity-audit.json), [three new startup images and hashes](interactive-boot-media.json), [source revisions](setup-identity-source-sha256.json). The separate startup ZIP contains the three corrected images; the documentation ZIP includes no Windows binaries or product keys.
