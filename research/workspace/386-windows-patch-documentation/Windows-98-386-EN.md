# Windows 98 patches for an Am386DX

Windows 98 First Edition reached the graphical installer and then the installed desktop on an emulated Am386DX at 40 MHz. The user subsequently confirmed completing its installation. The FE installer patch changes one byte in one `TEST` instruction. No installed FE kernel or driver instruction replacement is recorded in this experiment. A separate earlier Windows 98 Second Edition patch is documented below as a preliminary test, not as the FE patch.

The historical sections below record work through 5 October 2026; the 6 October update adds automatic CPU naming and revised ISO copies. Product keys are omitted.

## Versions and machine

The completed Windows 98 experiment uses **First Edition RTM**, `en_windows_98_a_101_rtm.iso`, corresponding to Windows 98 4.10.1998. Do not use these offsets for SE or another release.

The machine uses an ASUS ISA-386C, AMD Am386DX at 40 MHz, 32 MB RAM, a configured 387, ISA VGA, serial Microsoft mouse and ISA IDE. The FAT16 disk image is 528,482,304 bytes, or 504 MiB. Dynamic recompilation is disabled. Windows runs on the emulated 386; it is not using the host processor's instruction set.

Initial installer verification used 86Box 5.2 build 8000. The VM was later copied to 86Box 7.0 development build 10294, with the matching ROM tree. The development build source commit is `e18708b7697f4df2c5171d66aef0339c4ef38c41`. The archive and copied emulator files were checked against the downloaded package. The old VM was preserved.

## Why the installer refused the 386

`WIN98/W98SETUP.BIN` checks flags obtained from `GetWinFlags` before parsing command line options. The mask `06h` tests the CPU286 and CPU386 bits. Either bit causes rejection. `/NM` controls a later minimum hardware check and therefore cannot, by itself, bypass this earlier rejection.

The FE late check was identified at file offset `0x4AAB`. Its call is guarded by `DS:0772`; `/NM` clears that flag at file offset `0x32F3`. The CPU detector tests the EFLAGS AC bit. These locations were analysed, but were not patched in the final FE ISO.

## Exact FE modification

| Item | Value |
| --- | --- |
| Internal file | `WIN98/W98SETUP.BIN` |
| Instruction start in that file | `0x2E73` |
| Changed operand byte in that file | `0x2E77` |
| Changed byte in the ISO | `0x7071677` |
| Original mask | `06` |
| New mask | `02` |
| Total changed ISO bytes | **1** |
| Original instructions modified | **1 TEST** |
| Patch sites | **1** |

The original and patched nine byte sequences are:

```asm
; Original
F6 06 E6 57 06 0F 85 14 02
test byte ptr [57E6h], 06h
jne rejection

; Patched
F6 06 E6 57 02 0F 85 14 02
test byte ptr [57E6h], 02h
jne rejection
```

The conditional jump is unchanged. The new mask still rejects a 286 and allows a 386. It does not pretend that the 386 is a 486 or add missing CPU instructions.

| File | Recorded hash |
| --- | --- |
| Original ISO SHA1 | `13028dca2d703066728f8a574cfdf2ca79210c58` |
| Patched ISO SHA256 | `4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c` |
| Original W98SETUP.BIN SHA256 | `0e20b1e10686b48638937021815efab16c774d90e56dcb262deeb5c276859066` |

The output is `Windows 98 FE - 386 installer experimental.iso`. The full ISO comparison found exactly one different byte. The original ISO hash was checked again after writing the copy.

## Preparation and installation sequence

1. Extract and inspect the FE setup executable, its resources, relocations and CPU detector. Locate the early family gate and the later optional minimum hardware gate.
2. Run the original and patched early gate in Unicorn in 16 bit mode. Check the expected branch for four flag patterns: 286 `13h`, 386 `15h`, 486 `19h`, and the alternate 486 pattern `29h`.
3. Copy the original ISO, verify the original instruction bytes and file extent, write only the mask byte, and compare the complete ISO pair.
4. Prepare an independent FAT16 test disk and a DOS boot floppy with CD-ROM support. The floppy is based on Windows 98 SE DOS; the **installation payload remains FE from the FE CD**.
5. Use the recorded setup command:

```text
R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

6. `/NM` disables the later hardware checks; `/IS` skips the initial ScanDisk step; `/IE` skips creation of the emergency disk. The response file initially contains no product key. The key was entered by the user.
7. Verify that the graphical wizard starts, preparation completes and Setup reaches Product Key. The setup log records `version=262154,1998` and `Init:Setup initialization successful.`
8. Copy the stopped machine, disk, configuration and NVR to `win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7`. Configure keyboard capture; the observed release shortcut is Ctrl+Shift+G. The old 5.2 machine remains available.
9. Continue installation in 7.0. Pause or close the FE VM when prioritising Me. The FE desktop was visually observed with icons, taskbar, Welcome to Windows 98 and Channel Bar. The user subsequently reported completing the installation.

The changes to floppy boot files, response file, machine configuration and capture preference are supporting preparation. They are not additional binary CPU patches to installed Windows 98.

## Tests and attempts

There is **one preserved FE installer patch variant** and **eight gate test cases**: four CPU flag patterns for each of the original and patched versions. All passed. Installer execution was verified with two emulator versions. Those are two environments, not an exact count of installation attempts.

The 5.2 and 7.0 VM directories represent an original machine and a copied continuation. They do not establish two fresh installations. Manual starts, resets and user actions were not all logged separately, so the exact total of boot attempts cannot be recovered. A subsequent FE reboot has not been independently documented here after the user's final installation confirmation.

## Earlier Windows 98 SE experiment

The separate `win98se-386-audit` work produced a **one byte preliminary patch** to the later minimum hardware check in SE `WIN98/W98SETUP.BIN`:

```asm
; Original at file offset 0x4ACB
0B C0 75 1A       ; or ax,ax / jne success

; Experimental
0B C0 EB 1A       ; or ax,ax / jmp success
```

Only file offset `0x4ACD` changes: `75` to `EB`. This modifies **one JNE into JMP**, one site and one byte. Four branch tests passed, using detector result AX=0 and AX=1 for the original and experimental versions.

The input binary SHA256 is `b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7`; the experimental binary SHA256 is `8da44af78ea5cb19610637c14d4b3ba5f0a2055d73fcca24cfa5183e90bdd6e2`. The archived record does not verify a complete SE installation or installed SE desktop. This experiment must not be described as the one byte FE early gate patch.

Across these two distinct Windows 98 experiments there are two changed instructions in two different setup binaries. The completed FE VM requires the FE patch, not the sum of both patches.

## Reproduction and recovery

The FE generator is [patch_installer.py](../win98fe-386-audit/patch_installer.py). Its assertions bind it to the recorded ISO, original bytes and file extent. It refuses to overwrite an existing output ISO. It is an experiment script with local dependency paths, not a general installer patcher. Use a copy of the matching media and an isolated disk.

Original FE media and the old VM were preserved. Restoring the original ISO removes the installer gate change; it does not undo an existing installation. Keep a stopped disk backup before further guest file changes. Do not run two emulator instances on the same disk image.

## Evidence

- [FE patch manifest](../win98fe-386-audit/reports/installer-patch.json)
- [FE gate analysis](../win98fe-386-audit/reports/cpu-gate.json)
- [7.0 preparation](../win98fe-386-audit/reports/86box70-preparation.json)
- [SE preliminary generator](../win98se-386-audit/patch_setup.py)
- [SE preliminary manifest](../win98se-386-audit/reports/experimental-patch.json)
- [Attempt ledger](attempt-ledger.json) and [evidence hashes](source-evidence-sha256.json)

These results verify this media and configuration. They do not establish compatibility for every Windows 98 edition, processor variant, application or peripheral.

## Update — 6 October 2026: automatic processor naming

System Properties now has a patched naming path that uses Windows' own `GetWinFlags` result for processors without CPUID. It chooses the existing `80386` or `80486` text from the reported family. It does not hard-code 80386 or require a manually entered `Identifier`. Windows still uses the normal CPU registry value as a generated cache, which System Properties then reads.

The earlier installed FE machine already reported family 386 correctly; its missing label was a presentation-path problem. Its CPU was subsequently changed to Intel i386DX at 33 MHz. The old workaround added `Identifier=80386` manually. That workaround remains historical evidence, but is not included in this ISO update.

### Exact SYSDM change

The GenuineIntel path already saved `GetWinFlags` at segment offset `0x1004` and selected the legacy family at `0x10F1`. The no-CPUID paths for AuthenticAMD and missing/unrecognized vendors jumped to `0x1252` without generating a name. Two conditional branches now go to `0x1004`, reusing the existing local-variable save and family selection. AX/DX come from the immediately preceding real `GetWinFlags` call. The CPUID-present branch is unchanged. The original Intel path and its optional 80387 suffix remain available.

| Segment 1 / Segmento 1 | File offset / Offset de archivo | Before / Antes | After / Después | Destination / Destino |
| --- | --- | --- | --- | --- |
| `0x1148` | `0x2198` | `0F 84 06 01` | `0F 84 B8 FE` | `0x1252` → `0x1004` |
| `0x14A6` | `0x24F6` | `0F 84 A8 FD` | `0F 84 5A FB` | `0x1252` → `0x1004` |

This changes **two JE instructions, two instances and four operand bytes**, with **zero added instructions**. File size, NE segment tables, relocations and resources remain unchanged. Together with the one-byte installer TEST change, the FE media now contains **three modified original instruction instances/sites and five changed bytes in the uncompressed binaries**. This count excludes CAB/ISO metadata and compression.

| SHA256 item | Value |
| --- | --- |
| SYSDM.CPL before / antes | `80fe05c587784e6495b56d478619623b2891809bb6ea74e3b27a6829e130baf6` |
| SYSDM.CPL after / después | `3e3a5f67a5a2346e31acd24873efe8edba4abceae0ffe9852e8c8277d149ac5d` |

### Validation and installed-machine status

Six original-path cases, eight patched cases and two CPUID-present branch checks passed: **16 cases**. They execute the actual CPU-name routine and General-page read/display code in Unicorn with registry/string/UI APIs modeled. Patched cases start without `Identifier`, cover missing, AuthenticAMD, GenuineIntel and unknown vendors, and require 80386 for family 386 and 80486 for family 486. Full naming on modern CPUID processors was not retested. See [98fe-CPU-name-tests.json](98fe-CPU-name-tests.json).

The same two-branch candidate passed before ISO packaging; no additional machine-code revision was needed for the ISO. A stopped-disk registry cleanup was staged to remove the previous manual label while preserving all other **10,111 live keys**, allocation and file size. The user stopped Computer Use with Escape before that guest-disk installation. **The FE virtual disk has not received this automatic-name patch; the new ISO has.** Updating an ISO does not update an existing guest installation. For an existing FE guest, use the backed-up offline replacement and cleanup procedure in [prepare.py](../386-cpu-identification-audit/98fe/automatic-family-patch/prepare.py) and [install.py](../386-cpu-identification-audit/98fe/automatic-family-patch/install.py), with the VM stopped and fresh source verification. Those scripts are tied to the preserved local files; do not write a running VM's disk.

### ISO integration and reproduction

The new ISO is a separate copy of the earlier experimental installer ISO. The existing early CPU gate change remains present; continue starting Setup with `/NM` using the DOS/CD-ROM startup environment described earlier. These source discs had no El Torito boot catalog, and this update does not add one.

The patch is inside the CAB member Setup extracts. It is not an added registry label or a loose demonstration file. The original cabinets use solid compression and belong to a cabinet chain. To preserve all of that data, `build_cabinets.py` inserts one independent MSZIP folder between the first and last folders and directs the selected file record to it. The original compressed streams, cabinet set ID/index and previous/next links stay byte-identical. Other file records still resolve to their original stream and offset. Microsoft `makecab.exe` creates the new MSZIP stream.

The replacement cabinets are appended to the ISO. ISO 9660 and Joliet directory records point to the new extents, and both volume-size fields are updated. A full byte comparison confirms that only these metadata fields change in the old area; the old CAB bytes remain there as unreferenced data. This explains why ISO size and changed-byte counts differ from the few changed bytes in the extracted binaries.

| Item | Value |
| --- | --- |
| Output ISO | `Windows 98 FE - 386 automatic CPU detection.iso` |
| SHA256 | `fdf73fa3caf8ecc0ff2a3884281444ed573e4cdeb5cbb2d5a659d46177cd2cfd` |
| ISO bytes | 653,318,144 |
| Changed bytes in the old ISO area | 32 |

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
