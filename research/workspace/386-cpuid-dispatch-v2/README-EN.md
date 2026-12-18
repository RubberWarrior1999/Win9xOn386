# Revision 2: use the fallback only on a 386

28 November 2026. Applies to the FE, SE and Me patch sets. Revision 1 used
the fallback on a 486 too; revision 2 supersedes that CPU selection rule.

| Processor | Selected path |
| --- | --- |
| 386 without CPUID; AC cannot change | Historical 386 fallback |
| 486 without CPUID; AC can change | Original native instructions |
| 486 with CPUID, family 4 | Original native instructions |
| Family 5 and later | Original native instructions |

ID (EFLAGS bit 21) is tested and restored before CPUID. When leaf 1 is
available, family 4 or later selects the original instructions and a legacy
family below 4 selects the fallback. If CPUID or leaf 1 is unavailable, the
selector toggles AC (bit 18) and restores it. An immutable AC identifies the
386 path; a mutable AC identifies a 486-or-later instruction set. This does
not depend on a registry label. A reserved/invalid CPUID family below 4 is
handled conservatively as legacy; no support is claimed for invented or
contradictory processor signatures. The stock 286 rejection is retained.

The selector saves the original flags and general registers. Before probing
AC, it saves ESP, aligns the temporary stack down to a four-byte boundary,
and restores ESP afterward. This avoids misaligned dword stack accesses
while the probe temporarily enables AC on a normally word-aligned Win16
stack. Final registers, incoming AC/ID states, caller stack and tested flags
are restored before dispatch. Word-aligned (2 mod 4) stack tests start with
AC clear; tests starting with AC set use an aligned incoming stack.

The decision is made inside the binaries, not only during installation.
Switching the emulated CPU and rebooting does not require reinstalling to
select the other path. The native path uses original instructions relocated
behind the selector, which still adds overhead. The prior fallback bodies
remain unchanged. Real CPU-name detection and blank editable owner and
organization fields are retained. The existing Me real AC-detection fix is
common detection code, not an atomic-instruction fallback.

| System | Guard entries | Rebuilt CABs | Logical-folder members compared |
| --- | ---: | ---: | ---: |
| 98fe | 3 | 1 | 187 |
| 98se | 28 | 9 | 178 |
| me | 75 | 9 | 671 |

FE includes installer and SYSDM selection. SE includes the nine runtime DLLs,
installer and SYSDM. Me includes the ten runtime PE modules, VMM, NTKERN,
installer and SYSDM, integrating all fourteen historical runtime stages.
The original media VMM and NTKERN code matches the diagnosed versions; only
their relevant code objects change, without unrelated installed drivers.
SE retains the optional FIX386 Java recovery kit and original Java CABs.

The same revision-1 packaging strategy is retained: PE code is appended to
the last section, with updated sizes, attributes, checksum and relocation
directory; native branches and absolute operands are relocated. NE code
segments are copied to aligned extents with segment indices and original
relocation tables preserved. Kernel guards fit existing object pages. CAB
member sizes, folder offsets, frame counts and continuations reflect growth.
Every affected logical-folder member is extracted through Microsoft FDI and
compared. Both ISO9660 and Joliet payloads are checked against the baseline
or their exact replacement; boot identity fields and absence of keys are
checked independently. Working installed disks and Drive originals are not
changed. The older v1 ISO files are retained separately.

## Verification

- 13,720 assembled 32-bit selector executions across 98 PE/VxD entries.
- 1,816 assembled 16-bit selector executions across eight NE entries, with
  32 cases specifically checking a word-aligned stack on a no-CPUID 486.
- Twelve CPU/feature profiles, both initial AC/ID values when mutable, two
  arithmetic-flag patterns and two code-load addresses. The old-CPU AC/ID
  write behavior and CPUID results are explicitly modeled in Unicorn.
- 1,566 original-versus-native PE execution comparisons across 87 entries,
  three native profiles (486 without CPUID, 486 with CPUID and Pentium),
  two load bases and three data values. Registers, flags, control-flow exit,
  target memory and live caller stack match. VMM/NTKERN have guard-route
  tests and distribution-object checks, not these PE comparisons.
- 1,036 logical-folder member instances compared through Microsoft FDI.

These are software execution and extraction checks. **A full installation
and real 86Box boots on a 386, a CPUID-less 486 and later CPUs remain
untested for this revision.** No new test of every historical fallback body
is claimed. Keep the known working images until guest validation succeeds.

## Output ISO files

- `Windows 98 FE - CPU family fallback v2.iso` — SHA-256 `337bb6b5d25f4056c7c3e9ce8efe13c1dde0e1dbbdac6abd0157fd7de3be69ef`.
- `Windows 98 SE - CPU family fallback v2.iso` — SHA-256 `ac0ad7c25c483a2f02046939481afb97ace7b31ab9c7cee73ef8e1902c8a9ea2`.
- `Windows Me - CPU family fallback v2.iso` — SHA-256 `530c662add4580c8e167b6dc08974a29fc996cb2cfa3aee8a5711cabc706af41`.

The `.sha256.txt` files accompany the images. `test_guards_v2.py` is the
corrected guard suite; `test_native.py` compares native execution. Build
scripts and JSON evidence are included in the source/documentation ZIP;
Microsoft binaries, ISO/disk images, registry backups, keys and RAM captures
are excluded from that ZIP.

Architecture reference: [Intel AP-485, processor identification and CPUID](https://kib.kiev.ua/x86docs/Intel/AppNote485/241618-026.pdf),
including the AC-bit 386/486 distinction. Verification counts above come
from the local executable tests, not from the reference.
