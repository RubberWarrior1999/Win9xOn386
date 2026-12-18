Update: see [the final recipe audit](SUPEROPT-EN.md) for the corrected comparison, execution counts and current integration limits. The provenance-corrected NE audit is [here](NE-fastload-project-audit-classified.json).

The narrative below retains earlier investigation stages; their pending-test notes do not supersede the linked final status. Post-fixup equality refers to the common original-length segment payloads, not every appended helper byte.

# NE fastload reconstruction

The801EAFF0h read fault comes from stale fastload metadata after expanding DIBENG. The private constructor rebuilds the area without changing the page handler or fabricating PTEs. The later #GP0417:0935 has a separate cause: template bytes changed by R3. See [templates](TEMPLATES-EN.md).

| On-disk NE field | Contract |
|---|---|
|32h WORD|Logical sector alignment shift; zero uses9. Unit=1<<effectiveShift.|
|37h BYTE bit08h|Windows fastload enabled.|
|38h WORD|Fastload start, in logical sectors, not raw bytes.|
|3Ah WORD|Fastload length, in logical sectors, not raw bytes.|

These fields are interpreted only in a supported on-disk Windows NE header. Fields in an already loaded NE header are reused by the loader; they must not be compared as though retaining the disk layout. Old or OS/2 fields are not reinterpreted without their own contract.

## Causal FE proof

Original area[620h,20FA0h), length20980h; stale R3 segment5 at31830h, sizeE51Ch. Windows cache base801B9DE0h, end801DA760h. Computed source=base+(31830h−620h)=801EAFF0h:10890h beyond the cache end. CS013F:14F9 executes `F3 66 A5`, operand32/address16 REP MOVSD, DS:SI with SI0. The first DWORD atFF0h does not cross the next4KB boundary.

CR3=006B7000h; PDE physical006B7800h=0101D267h; PTE physical0101D7A8h=0006A000h; #PF error4. P=0 makes the PTE contents software state, not a valid frame address. The Windows handler distinguishes this source read from the earlier recoverable destination write. Full page-history evidence: [memory differential](MEMORY-EN.md).

## Reconstruction and controls

The entire original area, including unknown padding, is cloned; displaced preload bodies and complete fixup tables are appended. Physical positions and fastload fields are updated with WORD, EOF and alignment checks. Old copies, resources and name offsets are retained; padding is not assumed free. A segment without a physical sector is BSS, not a64KB file read. Zero-encoded size or allocation requires its64KB rules.

FE reconstructed start3FDD0h, length2EF20h (192288 bytes), segment5 file60750h; cache grows58784 bytes. This conservative reconstruction preserves unknown contents; it is not a size/performance optimization. Conventional control clears37h bit08h and both38h/3Ah words.

Original DIBENG/original fastload, expanded DIBENG/rebuilt fastload and expanded DIBENG/conventional loading were compared with identical Cirrus/Cx486DLC32MB configuration. Original and reconstructed full caches match their files byte for byte; all11 file-backed preload segments(1–8,18,19,21), including fixups, copy in bounds with exact bytes. Conventional loading uses no fastload. Original completes8/8 phases; both expanded controls reach the template #GP. After restoring templates, the reconstructed module completes8/8 on DLC and Am386.

Loaded post-fixup comparison:11 common preload payloads identical between original and template-repaired DLC;164 internal fixup sites resolve exactly and33 external fields match. Am386/DLC differences at six external sites are KERNEL.#178 __WINFLAGS values, not broken selectors. Segment5 E51Ch/minE51Ch has effective limitE51Fh; object19 size/min3138h has limit313Fh, with valid data and executable aliases. No descriptor limit widening was used.

## Automatic audit and reproduction

[`source/ne_fastload.py`](source/ne_fastload.py) contains the shared parser, audit and finalize modes.19 regression tests cover field units, bounds, omitted fixups,64KB/BSS cases, conventional loading and conservative reconstruction. The private constructor builds six NE variants across FE/SE/Me; the historical constructor is unchanged. [Regression results](fastload-regressions.json), [full cache/copy comparison](gangload-comparison.json), [cross-project inventory](NE-fastload-project-audit.json). Cross-project results distinguish hash-linked modified binaries from unpaired variants; lack of a manifest is not evidence a file was modified. Inventory exclusions and errors remain explicit. No other OS binaries are rewritten.

Use the template-safe constructor only after generating source-bound read certificates, as described in [template report](TEMPLATES-EN.md). Fastload coherence alone does not authorize a code transformation or establish runtime compatibility. ISO integration remains withheld while the extended matrix comparison is unresolved.

Field interpretation reference: [Wine NE field correction](https://list.winehq.org/hyperkitty/list/wine-gitlab%40list.winehq.org/message/FS6OAW42EHRPNINC37CK7HSJQ2HTZJSB/). [Intel80386 paging](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s05_02.htm). Runtime addresses, bounds and copied-byte results above are project measurements.
