# CAS loops considered for LOCK BTC and LOCK NOT

December 2, 2026 review for Windows 98 FE, 98 SE and Me. **No additional equivalent LOCK BTC or LOCK NOT replacement was established. No Windows binary or ISO was modified.** This does not prove that no other case exists along unresolved paths.

## Search

The pass reviewed 124 user PE positions after excluding 302 known data/operand matches from the inventory of 426. It also covered fifty user helper/import calls, 105 driver CompareExchange calls, and existing kernel/segmented candidates. Twenty-eight user-inline, twenty-two helper-call and twelve kernel/segmented bit/retry contexts were retained for review. These 62 contexts are not accepted replacements.

Recognition tracks the relation between expected and desired values. It includes NOT, XOR with all ones, immediate/register-held masks and constant-index BTC. Added 32-bit value identities include NEG/DEC, NEG/SUB 1, INC/NEG, ADD 1/NEG and -1 minus the old value. ADD or SUB 0x80000000 is recognized as toggling bit 31; addition of another power of two is not treated as a bit toggle. Normalization generates candidates without assuming flag equivalence. Seventeen positive/negative analyzer controls passed.

No additional single-bit or whole-operand complement relation appeared in the analyzed contexts. The known ACPI two-bit AND updates and NTKERN expected-word bit clear with full-word comparison success retain their rejection decisions from bit-cas-review. A nearby bit operation does not authorize removing a comparison condition.

Existing short neighborhoods around eighteen raw NE USE16 CAS contexts were checked for NOT/BTC/XOR -1 hints; none appeared. This did not establish any unresolved instruction boundary and is not a complete USE16 flow analysis.

## Nearby NOT instructions that do not invert the state

| System | File | CAS call RVA | State update |
| --- | --- | --- | --- |
| 98 FE | ACPI.SYS | 0x59f | old OR mask; mask includes bit 31 |
| 98 SE | ACPI.SYS | 0x619 | same OR update |
| Me | ACPI.SYS | 0x5f7 | same OR update |
| Me | NIC1394.SYS | 0x65aa | old AND NOT caller_mask; returns the complete old value |

ACPI's NOT instructions construct masks or examine previously clear bits. With old=0 and effective mask 0x80000001, the update writes 0x80000001. NOT would write 0xffffffff; BTC bit 31 would write 0x80000000. NIC1394 inverts a caller-supplied clear mask. A zero mask leaves the state unchanged, whereas NOT would invert it. nearby-NOT-decisions.json records original instructions, hashes and these static operand-value counterexamples, not complete driver executions.

## New tests

There were 5,024 synthetic comparisons in CPL 3, IOPL 0, comparing GPRs, EFLAGS, target/neighbor memory and live stack:

- 3,456 for 8/16/32-bit NOT, covering boundary/random values, four alignments, two flag states and a pre-atomic RAM update when IF=1.
- 1,568 for register-index BTC using indices 0, 3, 31, 32, 63, 64 and 0xffffffff, including alignment and RAM interference. The candidate masks an index copy to 0..31 and preserves the original register.
- Seven negative controls: three NOT widths with incorrect live flags and four unmasked BTC indices that address another word.

LOCK NOT leaves flags unchanged, while a successful CAS leaves equal-comparison flags. In the tested template, full old/new register values are dead and CMP reg,reg reconstructs those flags. Without reconstruction, the negative control fails even though memory and GPRs agree. This template is not assumed valid when a full old or new value remains live.

Register BTC wraps its index within the operand width. Memory BTC with a register index can instead select another word, so replacing BTC reg,index with LOCK BTC [ptr],index directly can change the address. Neighbor-memory comparisons expose that error. The tested contract returns only the previous bit and normalizes other flags in its continuation.

The previous 8,192 constant-index BTC comparisons for bits 0..31 remain in bit-cas-review/single-bit-tests.json. They were neither rerun nor included in the 5,024 new comparisons. Templates are not real Windows patch sites. There were no new 86Box boots or complete scheduler, NMI or MMIO tests.

## Delivery and limits

Existing CPU selectors/fallbacks remain: the 386 uses the alternative, while the 486 or later uses the corresponding native path. No CLI/STI was added and interrupt handling was not changed. All three R3 ISO hashes were checked against ISO-build.json and remain unchanged; ISO-unchanged.json records them.

The existing R3 source/documentation ZIP is updated with this report and sources, preserving other entries except the root READMEs/summary that link the report. source/ contains the audit, nearby cases, tests and finalizer. Reproduction requires the existing lab's inventory, originals, caches and dependencies. Indirect/generated paths, aliases and unproved boundaries remain limitations. Earlier reports retain their own scope and decisions.

Primary availability/semantics reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), LOCK, NOT and BTC entries. Specific sites and decisions come from local SHA-256-identified originals.
