# NIC1394 RVA4360: conditional Performance candidate

No driver or ISO has been integrated. This is Windows Me evidence. Active R6e NIC1394 payload identity remains a separate integration prerequisite.

| Item | Original | Alternative |
| --- | --- | --- |
| RVA | 4360h | 4360h |
| Bytes | `51 57 E8 0D 22 00 00` | `F0 09 4C 27 00 3B C9` |
| Local sequence | PUSH ECX; PUSH EDI; CALL 6574h | LOCK OR [EDI+0],ECX; CMP ECX,ECX |
| Size | 7 bytes | 7 bytes |
| Reclaimed bytes | — | 0 |

SIB27h has EDI base and no index; its explicit8bit displacement is zero. The final CMP recreates the original successful comparison's six arithmetic flags. No CLI, executed NOP, trampoline or per-operation CPU selector is introduced.

The existing successor stays at its addresses: EDX is overwritten at4367h, ECX at436Ah, EDI at436Dh and EAX at4370h. Full normal endpoint state agrees at4373h. Earlier N13d signature and deletion-state checks remain outside the candidate window.

## Evidence and limits

- Original module SHA256: `e898ef76287b0112b100edf8969c7622129dd44954a2e5e4b7e285ed79c5f416`.
- `NIC4360-atomic-projection-proof.json`:2 UNSAT and3 retained SAT negatives. Fixed-mask atomic update and projected normal endpoint only; live returns, mutable operands and missing final CMP remain explicit counterexamples.
- `NIC4360-writer-controls.json`:384 differential pairs with0/1/2 preceding writers and an optional subsequent writer. Full endpoint registers, flags, object bytes and live stack agree. Reference CAS instruction counts are24/35/46 including the four successor instructions, versus6 for the alternative. These are control counts, not cycle measurements.
- Both readonly-target cases fail writes. Their differing internal fault contexts are retained; Windows recovery is not certified.
- `NIC4360-entry-audit.json`:45 callback CFG instructions. Branch4348h→4360h is valid. Raw7922 at433Dh is inside CALL433Ch's operand on the documented path, not a confirmed JNS. No32bit RVA/VA literal or HIGHLOW relocation targets the window. Global indirect-entry closure is still open.

## Actual Me memory path

Constructor4236h allocates138h bytes, uses an8byte header, and publishes a130h N13d context. The target DWORD is allocation+24h. Bounds are SMT-proven under a nonwrapping allocation assumption.

Native NDIS.VXD registers synthetic NDIS.SYS with272 exports, distinct from162 DDB services. NdisAllocateMemoryWithTag resolves to object1:48E0h, then7D70h, then tail service VMM1A7h, whose actual target is object1:11326h. Length and three zero arguments are passed. The [NDIS5.x API documentation](https://learn.microsoft.com/en-us/previous-versions/windows/hardware/network/ff550767%28v%3Dvs.85%29) describes resident memory; the actual Me heap implementation and complete lifetime still require certification.

The callback table stores4236h/430Eh and is passed to NdisMCmRegisterAddressFamily at393Ah. Release helper5962h subtracts8 and calls NdisFreeMemory when its reference reaches zero. Provider dispatch, ownership and residency remain separate obligations.

## Timing preparation and admission

The prepared USE32 bank uses preserved R4 SHA256 `2ccdb054e31768d65ac9d69930077acea4054410b3e39812785ed4b7800d6bc9`, including its complete CPU selector/helper.55232 image bytes are relocated using833 HIGHLOW entries. A/A and ABBA/BAAB are prepared. R4 is not assumed to equal the current R6e payload.

Three RAM-only capability fixtures passed12 full-state controls and three synthetic-I/O windows. No image or VM was created and no native PIT timing is available yet. The failed initial fixture lacked the protected-mode GDT; R2 supplies the same flat descriptors as the real boot loader.

Outstanding gates: ordinary resident memory, permissions and lifetime; indirect entries/code observers; fault recovery; initialization-time CPU selection; native PIT; actual driver use; Windows regressions. Fixed-mask atomic OR does not require excluding writers to its target. This does not close other KS/NIC contracts or erase their counterexamples.

Instruction-count and TF/#DB differences belong to Performance. Strict/native references remain intact. Helper6574h has other callers and is not reclaimed as unused space.
