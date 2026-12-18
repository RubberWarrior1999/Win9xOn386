# Windows 98 FE, 98 SE and Me: 386 ISA revision R3

2026-12-02. All three R3 ISOs are built and file-verified. They remain experimental: complete new installations and real workloads in 86Box are untested. Input v2 ISOs were preserved and their hashes still match.

## Integrated contents

| System | Updated binaries versus v2 | BSWAPs with fallback | Rebuilt CABs | Verified CAB members |
| --- | ---: | ---: | ---: | ---: |
| 98fe | 16 | 541 | 16 | 1192 |
| 98se | 18 | 637 | 14 | 510 |
| me | 21 | 392 | 12 | 1103 |

The images integrate 55 binaries; 1570 original BSWAP instances have 386 alternatives, including retained earlier conversions. This counts original instructions served, not removed opcode bytes: native instructions remain on the 486-and-newer route. JSON reports give offsets, original bytes, trampolines, hashes and tests.

Each ISO starts from the complete corresponding v2 ISO. Required cabinets are replaced while other files, previous installation/runtime repairs, real CPU detection, SYSDM, recovery material and interactive identity fields are retained. An incomplete stock-file set is not used to overwrite earlier repairs.

## CPU selector and atomic operations

The 386 uses fallback code. The 486 and newer retain original BSWAP, XADD and CMPXCHG instructions. EFLAGS.ID protects CPUID; without a usable signature, AC distinguishes the 386 from a 486, including no-CPUID 486s. Registers and flags are preserved.

Fixed-exchange NTKERN XCHG paths and dead-old-return LOCK ADD paths are retained. Increment/decrement/add helpers that return results preserve those values and flags. User mode receives no CLI. Protected kernel helpers restore incoming IF, including IF=0, without unconditional STI.

Two-bit-clearing ACPI retry loops retain the protected LOCK AND alternative. R3 adds another ACPI case in each OS: it retains MOV/AND/BTS/ADC to calculate the new value, exchanges it with XCHG inside the protected region, and preserves old/new values and successful-CMPXCHG flags. This compound transformation is not reduced to an incomplete mask or addition. Helpers assume one CPU, ordinary RAM and maskable interrupts; they do not prove SMP, NMI, DMA or page-fault safety.

## KERNEL32 and InterlockedExchange

All three original KERNEL32 implementations were examined. InterlockedExchange already uses MOV / MOV / XCHG [ECX],EAX / RET 8. It is retained and passed 216 tests of memory update, old-value return, stack and flags. InterlockedCompareExchange contains conditional CMPXCHG followed by RET rather than a fixed-value retry loop; it is not replaced by unconditional XCHG. Interlocked imports were inventoried in 1454 modules; importing ExchangeAdd or CompareExchange does not make an operation Exchange.

## Previously deferred cases addressed

- All 113 PE sites deferred for branches or interior entry points now use backward windows, INT3-padding bridges or two-entry gateways. Normal gateway entry executes a relocated complete block; BSWAP entry reaches its separate selector. No register or flag is used as a marker.
- NEOM.DRV includes 258 BSWAP alternatives in each 98 edition. DIBENG.DLL has ten in each OS and Me NVDisp has all 24 identified cases. Segment indices and fixup tables are preserved; stolen spans avoid fixup operands. USE32 segments are decoded as 32-bit code and remain below the 64 KiB segment limit.
- Me DISKVSD.VXD has four alternatives. A logical/physical page is added, page tables/indices updated, original fixup records retained and file offsets for names/version resources relocated. Loaded object images, including BSS and final partial-page zero fill, were compared before applying code edits.

NOT, NEG, BTS/BTR/BTC, SUB and the other reviewed operations remain supported by template tests; no OS sites were invented to fill a list. Variable bit indices require register-versus-memory range analysis. Comparisons that represent algorithm conditions are preserved.

## Media construction and verification

CAB folder chains retain names, indices and continuation relationships while lengths and offsets are updated. Microsoft FDI extracted and compared all 2805 affected members, including unchanged files. FE DRIVER20/DRIVER21 needed a corrected cut: growth had advanced the split past the end of a file that needed continuation. The verified cut preserves that continuation.

Every pre-existing ISO9660 and Joliet file was compared. Only merged CABs and the updated note differ, plus the new R3 note. The El Torito catalog changes only the startup-image LBA; the interactive startup image is byte-identical. No user name, organization or key is added to that startup image. SHA-256 files accompany the ISOs and ISO-build.json records them.

R2/R3 block comparisons total 108576; the 216 InterlockedExchange tests are recorded separately. The 6720 template comparisons are synthetic, not additional modified Windows sites. Tested routes include 386, no-CPUID 486, CPUID-capable 486 and Pentium at two load bases. GPRs, EFLAGS and live written memory are compared; dead stack scratch below incoming ESP is excluded. Unicorn and simulated RAM do not replace real devices or MMIO behavior.

## Limits and follow-up

The broad inventory covers 6890 distinct MZ files. Instruction-like bytes can be data or firmware; ambiguous matches are preserved. VxD review follows DDB descriptors, services, fixups and direct calls/branches, recognizing inline service DWORDs after INT 20h. Indirect callbacks remain a tracking limit; not reaching a site does not itself prove that it is data. Known NTKERN helpers have separate specific checks. Nested optional cabinets are not claimed to be exhaustively converted.

Fresh installation, boot and networking/graphics/audio/hardware workloads in 86Box remain outstanding. No claim is made that every path of every driver is free of post-386 instructions. Unconfirmed matches are documented without blind rewriting.

`iteration-log.json` separates this expansion from historical installation attempts. There was one final R3 binary-test pass, one run building all three ISOs and zero new guest boots. Preparation errors, partial-page verification correction and CAB repair are recorded.

The package includes 55 merged binaries, source and reports. Reproduction requires the v2 ISOs and existing workspace dependencies. Order: PE/NE/DISKVSD builders, R3 tests, media preparation, win9x-r3-resume-cabs.py, ISO builder and finalizer. Manifests record the CAB correction. Compression and metadata may change block layout; verification requires exact member contents rather than promising identical ISO hashes on another machine.

Format references: [Open Watcom LE/VxD structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeflat.h) and [NE structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h). Specific offsets, modifications and results derive from hash-identified local files.

## Additional user-mode review

The CMPXCHG/helper/caller search was expanded for FE/SE/Me. No further binary change was justified: R3 ISO hashes remain unchanged. MTXDM.DLL is correctly treated as user code rather than inferred kernel code from Subsystem=NATIVE; no CLI was added to that DLL. There were 20,480 actual-binary comparisons in CPL 3/IOPL 0, 4,320 synthetic comparisons and five counterexample families rejecting invalid changes. See [the complete English report](../user-cas-review/README-EN.md), or user-cas-review/README-EN.md inside the updated ZIP. Unresolved instruction boundaries and indirect paths remain documented; no new 86Box boot occurred.

## Indirect-flow and fixed-constant follow-up

Ninety-two byte matches were documented as data and PE/NE/LE tracing was extended, including selector-only fixups, KERNEL32 pointers and bounded tables. CAS with zero and other fixed values were investigated; no additional ISO change was justified. The 6,912 template comparisons are not new patched sites. See [the English report](../indirect-review/README-EN.md) and indirect-review inside the ZIP. Remaining cases and evidence tiers are in remaining.json.

## CAS and the previous bit

The Server 2003 BTR/BTS references were checked and the pattern searched in FE/SE/Me. There were 24,576 template comparisons, 128 reference FLTMGR whole-function comparisons and 256 through the two kernel continuations. ACPI changes two bits despite observing one; the NTKERN helper returns full comparison success. No new 9x replacement or ISO change was made. See [the English report](../bit-cas-review/README-EN.md), also under bit-cas-review in the ZIP.

## CAS with BTC and NOT

The extended FE/SE/Me search established no new LOCK BTC/LOCK NOT replacement. Four nearby-NOT contexts operate on masks. There were 5,024 new template comparisons, seventeen recognition controls and seven negative controls. ISO files and CPU selectors remain unchanged. See [the English report](../toggle-cas-review/README-EN.md), also under toggle-cas-review in the ZIP.
