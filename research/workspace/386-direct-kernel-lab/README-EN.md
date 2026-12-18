# 80386-compatible instruction experiment for Windows 9x

Date: 2026-12-02. Status: experimental binaries; a Windows boot in 86Box remains untested. This directory contains two new Me copies. Existing v2 ISOs, disks and release files are preserved; 28 input files were checked against their recorded hashes.

## CPU selector preserved

The 386 uses fallback code. The 486 and newer processors retain the original BSWAP, XADD and CMPXCHG instructions at each selected site. Detection attempts CPUID only when available; without a usable signature it uses EFLAGS.AC to distinguish the 386 from a 486. A 486 without CPUID takes the native path. Original instructions remain in the files for this path.

All selector and native-block bytes in the two modified binaries match v2. Actual entries and dispatchers at the four changed sites were also executed with modeled 386, no-CPUID 486, CPUID-capable 486 and Pentium profiles.

## XADD with a dead old-value result

The nine previously patched LOCK XADD sites in Me TCPIP.SYS were checked. Seven read the old EAX, AX or AH value. One reaches ExfInterlockedAddUlong before a proved overwrite; it remains unchanged pending callee ABI/body proof. One permits direct replacement: RVA 0xF787.

```asm
; Original, preserved for the 486 and newer
lock xadd dword ptr [ecx],eax
mov eax,0x2bf7

; Experimental 386 fallback
lock add dword ptr [ecx],eax
mov eax,0x2bf7
```

MOV immediately discards the entire old EAX value. Both additions update the same memory and arithmetic flags. The new block needs no CLI. The existing fallback at RVA 0x37017 was replaced: 46 bytes become 13 useful bytes with NOP padding. Relocations are preserved and the PE checksum is recalculated. The diff changes 48 bytes including padding and checksum; this is not a count of changed instructions.

## Me NTKERN helpers

Three additional fallback variants were prepared for increment, decrement and exchange-add. These cases DO return a value, so an isolated LOCK ADD replacement is insufficient. Reading memory and calculating the return value are protected with CLI on a single-CPU system. The incoming IF state is restored, including IF=0; there is no unconditional STI.

```asm
; Increment, inside a block preserving IF and EDX
mov eax,[ecx]
add eax,1
lock inc dword ptr [ecx]

; Decrement, inside the same type of block
mov eax,[ecx]
add eax,-1
lock dec dword ptr [ecx]

; ExchangeAdd: EDX is the addend; EAX returns the old value
mov eax,[ecx]
lock add dword ptr [ecx],edx
```

ADD on EAX prepares CF to match the original XADD; INC/DEC preserve that CF and produce the other arithmetic flags. Restoration merges result flags with incoming IF. For decrement, simply using ADD [mem],-1 followed by a load causes an actual AF difference; the tests include that counterexample. LOCK alone does not protect the separate read used to calculate the returned value: normal interrupt exclusion remains necessary for these variants.

The matching distribution NTKERN.VXD was used, rather than a differently composed installed VMM32. Three new stubs occupy already allocated spare bytes in object 1, increasing its size from 64896 to 65012 within its existing 65536-byte capacity. Previous fallback entries jump to the new stubs. Selectors, native paths, other objects, page tables and fixups are unchanged. This is a compatibility experiment; no performance improvement has been measured for these CLI-plus-LOCK helpers.

## FE, SE, CMPXCHG and BSWAP review

A candidate inventory covers VMM and NTKERN in FE, SE and Me, scanning file-backed executable USE32 objects. Linear disassembly alone does not prove function boundaries or execution and can decode data as instructions.

The examined FE/SE XADD helpers return EAX and do not meet the dead-return criterion. Reviewed CMPXCHG exchange loops write EDX rather than simply computing old value plus a constant. Five inline Me sites perform conditional exchange and report success; they are not atomic increments. CMPXCHG8B candidates require analysis of the whole 64-bit/structured update; a 32-bit addition cannot replace it. No additional conversion of these sites to LOCK INC/DEC/ADD was justified.

Existing compatible TCPIP.SYS BSWAP sequences are retained: PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. They preserve flags and use trampolines because they cannot fit the two-byte BSWAP slot. No new exception handler was added. User-mode DLLs remain unchanged; KERNEL32.DLL is user mode and receives no CLI.

## Validation and limits

- 13824 comparisons of original and replacement instruction semantics, covering edge/random values, both IF states, flags, registers, memory and unaligned memory in the direct TCPIP case.
- 320 comparisons executing actual entries and selectors from re-read output binaries, with AC/ID mutability and CPUID explicitly modeled.
- 384 comparisons with a normal-interrupt model adding 7 to the same counter before/after the atomic update with IF enabled/disabled.
- Total: 14528 successful comparisons. JSON reports and reproducible source provide the details.

Unicorn checks instruction semantics; it is not a real 386 hardware test. The interrupt tests model interleavings at instruction boundaries. Windows boot, networking and real workload tests in 86Box remain outstanding. SMP, NMI, DMA, page faults and exception unwinding were not tested. These results do not permit CLI in user mode or arbitrary CMPXCHG/XADD substitutions.

## Files and reproduction

The copies are `me/TCPIP.SYS` and `me/NTKERN.VXD`. They have not been installed in a guest or integrated into an ISO. Hashes are recorded in build-report.json and SHA256SUMS.txt. Existing v2 remains the available installation media.

From PowerShell in the same workspace with its existing dependencies:

```powershell
python .\build-lab.py --out C:\Users\user\Downloads\386-direct-kernel-lab
python .\finish-lab.py
```

Offsets apply only to the input hashes in the reports. A matching filename is insufficient. The first script verifies input bytes and hashes before building; the second adds tests and documentation. The ZIP is created outside the output directory.

Architecture reference: [Intel manuals, volume 2 for ADD, XADD, INC, DEC, BSWAP and CMPXCHG; volume 3 for privilege and interrupts](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Site classifications and test results derive from the local files identified in the reports.
