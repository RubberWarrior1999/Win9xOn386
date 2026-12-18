# CAS where only the previous bit is needed

December 2, 2026 review for Windows 98 FE, 98 SE and Me. **No additional Windows 9x replacement was accepted; R3 ISO hashes are unchanged.** The three supplied Server 2003 examples match the pattern in the local SHA-256-identified originals.

## Server 2003 positive references

| Binary | CMPXCHG RVA | Recognized transform | Observed result use |
| --- | --- | --- | --- |
| NTOSKRNL | 0x1177e3 | AND with -9: clear bit 3 | TEST AL,8 after retry |
| NTKRNLMP | 0x12636b | AND with -9: clear bit 3 | TEST AL,8 after retry |
| FLTMGR | 0x1a033 | OR with 1: set bit 0 | TEST DL,AL; returned status depends on that bit |

These masks are held in registers, not necessarily encoded as immediate AND/OR operands. Recognition includes PUSH -9/POP EDX, XOR/INC constructing 1, and AL/AH/AX transforms preserving upper bits. reference-pattern-tests.json records three matches and five analyzer controls. These RVAs belong to the identified binaries and cannot be transferred to Windows 9x.

FLTMGR was compared against LOCK BTS bit 0 with CF materialized for the original TEST. There were 128 whole-function comparisons through return, covering GPRs, EFLAGS, target memory and live stack. The two kernels passed another 256 comparisons through the common continuation where OR EAX,-1 fully overwrites the old value. The bit-taken path loads EAX from other data earlier; the other path overwrites it at that continuation. This continuation check is not presented as executing the entire kernel function.

All candidate edits existed only in instruction-emulator memory. **No Server 2003 binary or ISO was modified.** The kernels' relative fragments used fixture base 0x01000000 to avoid the GDT scratch region, with scenario data prepared separately. These are not Windows scheduler/device tests.

## Search in FE, SE and Me

The pass began with 426 user PE positions from the expanded inventory. It excluded 302 previously classified data/operand hits and retained 124 for this search. It also reviewed fifty user helper/import calls, 105 driver CompareExchange calls, and existing kernel/segmented instruction candidates. Unconfirmed USE16 NE byte matches were not upgraded to executable instructions by assumption.

The analyzer tracks expected-to-desired bit-mask relations for AND/OR/XOR/BTS/BTR/BTC, including register-held masks and subregister transforms. A bit relation alone does not prove that the comparison may disappear: target address, retry, algorithm conditions and all live values/flags still matter.

There were 28 user-inline, 22 helper-call and 12 kernel/segmented bit/retry contexts retained for review. These are candidate contexts, not 62 accepted opportunities. Only one single-bit update relation appeared in the analyzed 9x files: Me NTKERN, discussed below.

## Rejected actual cases

| System and file | CMPXCHG RVA | Reason |
| --- | --- | --- |
| 98 FE ACPI.SYS | 0x2477 | AND 0xfffffffc clears two bits; later code observes only old bit 0. |
| 98 SE ACPI.SYS | 0x25c5 | Same two-bit update. |
| Me ACPI.SYS | 0x25b2 | Same two-bit update. |
| Me NTKERN.VXD, object 1 | 0xbbb8 | Clears expected bit 0, but returns full-word comparison success, not the old bit. No pure retry loop. |

For ACPI, starting from memory value 2, the original writes 0 while a single BTR bit 0 leaves 2. The returned bit can agree while the update is wrong. Existing R3 protected LOCK AND fallbacks were retained.

For NTKERN, expected=1 and actual=5 makes CAS fail, leave 5 and return false. BTR would write 4 and return old bit 1. With expected=actual=4, CAS succeeds even though old bit 0 was clear: comparison success and previous bit are different results. actual-case-tests.json records nineteen input cases across these four real sites. None of the rejected candidates was applied to Windows.

Other contexts retain count/state guards, compound calculations, publication effects or insufficient evidence for a single-bit primitive. Existing CPU selectors and user/kernel handling were not changed.

## Tests of the valid substitution contract

There were **24,576 synthetic comparisons in CPL 3, IOPL 0**, covering BTS/BTR/BTC for bits 0..31, boundary/random values, four alignments, IF clear/set and a modeled RAM update before the atomic operation. GPRs, final flags, target memory and live stack are compared.

Only the previous bit is returned through CF in these templates; full-value results are dead. BTS/BTR/BTC do not automatically reproduce every CMPXCHG flag: the consumer must materialize the bit and preserve or reconstruct any live flags. Two separate bit updates also do not automatically preserve the atomicity of one combined update.

Template comparisons are not new Windows patch sites. There were no new 86Box boots. Indirect/generated paths, aliasing and unresolved boundaries remain limits. The Server 2003 patterns are useful search references, but this pass did not establish an additional equivalent FE/SE/Me replacement.

Sources are under source/. Reproduction requires the existing lab's originals, inventories, decoded caches or regeneration, and Python dependencies. Run bit-cas-audit, reference-tests, bit-cas-tests, actual-tests and the finalizer. summary.json and site-decisions.json separate evidence and decisions.

Primary references: [Intel 80386 manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [BTR](https://intel.github.io/SDM/instruction/BTR.html), [BTS](https://intel.github.io/SDM/instruction/BTS.html), [BTC](https://intel.github.io/SDM/instruction/BTC.html). Specific offsets and outcomes come from hash-identified local binaries.
