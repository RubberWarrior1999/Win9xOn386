# Windows 9x on a 386: expanded R2 experiment

2026-12-02. Status: **experimental**. Binaries have been prepared and compared; they have not been boot-tested in 86Box or integrated into current ISOs/guest disks. This is not a complete patch of every driver and component.

## Prepared changes

| System | New modules | New BSWAPs | Direct LOCK ADD | CLI + LOCK AND | Fixed-exchange XCHG |
| --- | ---: | ---: | ---: | ---: | ---: |
| 98fe | 13 + 1 NTKERN | 243 | 1 | 1 | 1 |
| 98se | 15 + 1 NTKERN | 332 | 1 | 1 | 1 |
| me | 16 + 1 NTKERN | 293 | 1 | 1 | 1 |

There are 47 new modules and 868 original BSWAP instruction instances with new fallbacks. BSWAP counts refer to original instructions, not bytes or stubs: some stubs contain two BSWAPs. Original instructions remain available on the native route.

The package also preserves the first experimental Me TCPIP.SYS with direct LOCK ADD at RVA 0xF787 and its 15 earlier BSWAP conversions. It retains the three R1 Me increment/decrement/exchange-add helpers and adds a CLI-plus-LOCK-ADD alternative to the identified FE/SE exchange-add helpers. The two MSJAVA.DLL XCHG conversions in SE/Me were already in v2 and remain unchanged.

## CPU selector

The 386 uses compatible sequences. A 486 or newer executes the original instructions at the selected site. Without CPUID, EFLAGS.AC distinguishes the 386 from a 486. Tested routes include 386, no-CPUID 486, CPUID-capable 486 and Pentium. New NTKERN guards share a selector in verified unused object bytes; page tables, fixups and other objects are preserved.

## Fixed exchanges with XCHG

One fixed-value exchange loop was identified in each system's NTKERN. EDX remains fixed and the back edge repeats CMPXCHG without resetting expected EAX to a constant or recalculating arithmetic. The 386 alternative is:

```asm
mov eax,edx
xchg dword ptr [ecx],eax
cmp eax,eax
```

Memory XCHG retains exchange atomicity and returns the previous value. CMP reproduces successful-CMPXCHG status flags. This path needs no CLI. Tests also force an initial failed comparison: the original retries while XCHG obtains the same result with one exchange.

An isolated conditional exchange is not replaced by XCHG. Nor is a loop that resets its expected value, waits for a specific condition or recalculates a transformation after failure. A counterexample is included: with memory=2, expected=0 and desired=7, CMPXCHG keeps 2 whereas an incorrect XCHG writes 7.

## Arithmetic and logical operations

Canonical retry patterns were reviewed for INC, DEC, ADD, SUB, AND, OR, XOR, NOT, NEG, BTS, BTR and BTC. The comparison must only implement interference retries, the target must stay the same, and required outputs/flags must survive. Complex or ambiguous cases remain unchanged.

Each ACPI.SYS contains:

```asm
retry:
mov edx,eax
and edx,0xfffffffc
lock cmpxchg dword ptr [ecx],edx
jne retry
```

Following code needs a bit from the old EAX value. The alternative preserves EAX/EDX, protects the load/calculation with CLI, updates memory with LOCK AND and reproduces successful-comparison flags. Incoming IF is restored, including IF=0; there is no unconditional STI. These variants assume one CPU, ordinary RAM and maskable interrupts. CLI does not prove safety against SMP, NMI, DMA or page faults.

Each WBEMCOMN.DLL discards one LOCK XADD old-value result with a full EAX overwrite. Those three sites use LOCK ADD without CLI or a new user-mode handler. XADD sites with live or unproved results remain unchanged.

NOT, NEG, BTS, BTR, BTC and SUB were included in classification and template tests. No additional confirmed sites of those types were found in the reviewed set. No substitutions were invented merely to fill a list. Constant single-bit masks can use BTS/BTR/BTC in templates. A variable bit index requires checking register-versus-memory bit-range semantics and is rejected for direct substitution. CF and other outputs must be checked before conversion.

## BSWAP and remaining coverage

386 sequences preserve flags and scratch registers. EAX uses PUSHFD / XCHG AL,AH / ROL EAX,16 / XCHG AL,AH / POPFD. Registers without eight-bit halves temporarily use a saved EAX. Trampolines retain native 486 code. BSWAP ESP matches and ambiguous byte patterns are not blindly rewritten.

The inventory covers 6890 distinct MZ files from the main distribution folders, extracting members of the available MSCF cabinets and reading direct MZ files. Me CATALOG.CAB is ASN.1 SignedData rather than an MSCF cabinet and is recorded separately. NE USE32 segments were decoded as 32-bit code.

PE control-flow decoding starts at entries, exports, direct calls/branches and selected relocated function pointers. It is conservative and incomplete for indirect flow; it does not prove runtime execution. Linear decoding also finds instruction-like bytes in data tables. Interior entry points, unsafe stolen call/return spans, ambiguous instructions and other difficult cases are deferred. General NE/LE rewriting needs additional work; only the identified NTKERN helpers were changed. Nested cabinets and subsequently generated installed containers are not covered by an exhaustive claim.

## Validation

- 65184 comparisons on actual R2 binaries, including CPU routes and PE relocation at two load bases. Complete GPRs, EFLAGS and written live memory are compared; dead stack scratch below incoming ESP is excluded.
- 6720 synthetic template comparisons for twelve operators. These are NOT additional modified Windows instruction instances.
- Three unsafe examples are rejected: conditional CAS, reset expected value and an unnormalized variable bit index.
- 28 v2 input binaries verified against their recorded hashes and preserved.

Tests use Unicorn and explicitly modeled AC/ID/CPUID. Fault-mapped operand RAM does not represent real devices or MMIO effects. Boot, installation, networking, multimedia and real-driver tests in 86Box remain outstanding. No measured speedup or whole-module compatibility with all other 386 instruction requirements is claimed.

`iteration-log.json` records this expansion: two NTKERN builder runs, three PE builder runs, three PE test runs and zero guest boot attempts. The first NTKERN run stopped at bytes that were not free space; the first PE test run had simulation-fixture errors that were corrected. These counts are separate from historical installation attempts.

## Files and use

`98fe/NTKERN.VXD`, `98se/NTKERN.VXD`, `me/NTKERN.VXD` and `me/TCPIP.SYS` are laboratory copies. Additional PE components are in `PE/<system>/`. JSON records provide hashes, original/new bytes, offsets, classifications and tests. `PE/deferred.json` explains deferred cases, including some already covered by v2. The ZIP contains reports and documentation without extracted original files.

These NTKERN files are distribution components. An installed Windows with NTKERN inside VMM32 needs matching container handling; copying this standalone file is not a verified installed-system update. CAB/ISO integration and guest testing remain outstanding.

`source/` reproduces the work in the same workspace with the original inputs and existing dependencies. Order: build R1 with `build-lab.py`; run full audit, refinement/classification and operator refresh; build `win9x-exchange-r2.py`; build/test the PE files; run template tests. Offsets apply only to recorded input hashes. Existing v2 ISOs remain the current installation media.

Reference: [Intel manuals, volume 2 for instruction semantics and volume 3 for privilege/interrupts](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html). Specific findings and counts derive from the local files identified in the JSON reports.
