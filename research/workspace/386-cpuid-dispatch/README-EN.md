# CPU-family dispatch for Windows 98 FE, 98 SE and Me

Revision: 28 November 2026. Experimental ISO images; no installed disk or original Drive image was modified.

The selector first tests whether EFLAGS.ID (bit 21) can change and restores the original flags. Only then may it execute CPUID. It checks that basic leaf 1 is available before reading the processor signature. Base family 5 or above executes copied original instructions; base family 4 or below uses the previous compatibility routine. A 486 with CPUID deliberately uses the fallback. When CPUID or leaf 1 is unavailable, selection conservatively uses the fallback. Extended family is relevant only for base family 15, already above the threshold. Registers, flags and the caller's live stack are restored before either path. The selector runs at patched entries inside Windows and the installer, so changing the emulated CPU does not require reinstalling to choose a route. There is selector overhead even on the native path; no performance claim is made.

Installers also test their existing legacy CPU flags before entering any 386-only instruction, preserving stock rejection of a 286. No 286 support is claimed. Real processor naming is retained without a fixed registry label, and owner/organization fields remain blank. The existing Me AC-bit correction remains a common detection correction; it is not an emulation of the patched atomic instructions.

| System | Changed binary files, including installer | Guard entries | Rebuilt CABs | Folder members verified |
| --- | ---: | ---: | ---: | ---: |
| 98fe | 2 | 3 | 1 | 187 |
| 98se | 11 | 28 | 9 | 178 |
| me | 14 | 75 | 9 | 671 |

FE receives guarded installer and SYSDM paths. SE receives guarded versions of its nine runtime DLLs, installer and SYSDM. Me receives its ten historical runtime PE modules, VMM and NTKERN code, installer and SYSDM, with automatic processor detection retained. The earlier archived Me ISO contained only installer/detection changes; this revision additionally integrates all fourteen historical runtime repair stages. The media VMM32 contains only the matching distribution VMM; NTKERN is patched in its own distribution file. The entire driver set of an installed machine is not transplanted.

For PE modules the guarded code is appended to the last section. Section sizes/attributes, image size, checksum and base-relocation directory are updated. Native stolen instruction blocks retain relative branch destinations and relocated absolute operands. Existing imports and exports remain at their old RVAs. Kernel guards fit within existing VMM/NTKERN object pages; page counts and unrelated code/fixups are retained. In NE files the changed code segment is copied to an appended aligned extent, keeping its segment index, original offsets and relocation table, with updated segment file position, length and allocation. Both original and compatibility conditional branches are retained.

CAB members grew. Their sizes and folder offsets are updated; whole affected logical folder chains are recompressed as MSZIP. Cabinet continuations move to account for growth. Original names, folder indices and cabinet links remain, while compressed frame counts and file tables reflect the new bytes. Microsoft FDI extracted and compared every member of the affected logical folders: 1,036 member instances total, including unchanged files. ISO9660 and Joliet comparisons verify every baseline file against its original or exact intended replacement. Embedded startup images use blank editable identity fields and contain no product key. SE's optional FIX386 Java recovery kit is retained.

## Verification and limits

- 3,136 actual 32-bit guard executions across 98 PE/VxD entries, eight explicitly modeled CPU/CPUID profiles, two load bases and two flag states.
- 268 actual 16-bit guard executions across eight NE entries, including 286 stock rejection without reaching 386 instructions, no-CPUID 386/486, CPUID 486, Pentium, P6, extended family and unavailable leaf 1.
- 522 original-versus-guarded native PE execution comparisons at two bases, including registers, flags, target memory, caller stack and control-flow exit. These cover 87 PE entries. VMM/NTKERN have route/register/flag tests and distribution-object identity checks, not these additional PE execution comparisons.
- Historical fallback code was retained and its destinations preserved. The earlier semantic tests remain historical evidence; no fresh full execution comparison of every fallback body is claimed in this revision.
- **A full new Windows installation and 86Box boot on both a 386 and a family-5-or-later CPU have not yet been tested.** Old-CPU ID-bit and CPUID behavior is explicitly modeled in Unicorn; this is not a hardware run. Existing working Drive ISO images and installed VM disks are preserved.

## Outputs

- `Windows 98 FE - CPU family fallback v1.iso` — SHA-256 `be6bd9f9d7b9214d994a0162c4d46a24f641ceb4d4a461edfe36fa67ea9e5c7f`.
- `Windows 98 SE - CPU family fallback v1.iso` — SHA-256 `a0beefaa64ec423abd0d5954f74672f411c299b8efb0c7cd6ee32961ed09e6f1`.
- `Windows Me - CPU family fallback v1.iso` — SHA-256 `c2403212b0768140d2bf4a63ee6250678ac637f0b55b6d04822a0e4052c2edca`.

The accompanying `.sha256.txt` files contain the hashes. Build scripts and JSON evidence are in this folder; source/verification ZIP intentionally excludes Microsoft binaries, ISO images, disk images, registry backups, product keys and memory captures.

Architecture reference: [Intel IA-32 basic architecture manual, CPUID and EFLAGS.ID](https://cdrdv2-public.intel.com/843827/253665-sdm-vol-1-dec-24.pdf). The local execution tests, rather than this reference, support the validation counts above.
