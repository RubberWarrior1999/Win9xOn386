Update: see [the final recipe audit](SUPEROPT-EN.md) for the corrected comparison, execution counts and current integration limits. The provenance-corrected NE audit is [here](NE-fastload-project-audit-classified.json).

The narrative below retains earlier investigation stages; their pending-test notes do not supersede the linked final status. Post-fixup equality refers to the common original-length segment payloads, not every appended helper byte.

# DIBENG dynamic templates and read references

The auditor and space certifier now include `dynamic_code_generation_templates`. All42 recipes and ten R3 windows are protected in FE, SE and Me. The repair is built privately; ISO and strict references are unchanged. Extended validation remains open: an experimental variant with pending results is not promoted.

## Cause of #GP0417:0935

R3 replaced code that DIBENG also observes as data. At segment5:1243, `REP MOVSB` reads descriptor35C7h (`source=3577h,length=5`) and copies its bytes to object19:0934h. Original `8B0683C604` became `AD00009090`: `AD` was part of a JMP displacement, not a LODSD optimization. The far return at5:E5 correctly reaches0417:0934. `LODSD` loadsFFFFFFFFh; at0935, `00 00 / ADD byte [EAX],AL` exceeds the DS limit2FFh and raises #GP(0) before paging. CR2 is stale.

CS0417 base801985C0 limit313F access40FB; DS155F base801D91C0 limit2FF access10F3; ES200F base801DFC80 limitBF; SS03FF base8016ABC0 limit5F; FS03F7 aliases object19 as data. EAXFFFFFFFF ECX000003FF EDX04170934 EBX0 ESP40 EBPC2781B86 ESI2E8 EDI20. Saved EFLAGS10202. Full raw descriptors, loaded segment bodies and fixup evidence: [NE-template-runtime-analysis.json](NE-template-runtime-analysis.json).

This fault is independent of the earlier fastload defect: it occurs with rebuilt fastload and conventional loading; reconstructed copies were already in bounds and byte exact. Restoring59 bytes in ten windows retains expanded sizeE51Ch, minimum allocation, fixups and fastload. Restoration removes ten active source detours; retired helpers remain reserved and are not reused. This is not a new helper reintegration or a measured speedup.

## Ten protected windows (segment5; exclusive end)

| Range | R3 bytes | Restored original bytes |
|---|---|---|
| `34F4–34FB` | `e9f7a900009090` | `0fc88b0683ee04` |
| `34FB–3502` | `e990aa00009090` | `0fc88b1e83c604` |
| `351A–3521` | `e911ab00009090` | `0fcb8b1e83ee04` |
| `3521–3526` | `e9aaab0000` | `0fcb668b06` |
| `3543–3548` | `e924ac0000` | `0fc8668b06` |
| `354B–3550` | `e9b8ac0000` | `0fc8668b1e` |
| `356D–3572` | `e932ad0000` | `0fcb668b1e` |
| `3575–357C` | `e9c6ad00009090` | `0fcb8b0683c604` |
| `35A4–35AA` | `e937ae000090` | `0fc80facd808` |
| `35B5–35BA` | `e9c6ae0000` | `0fc8dd3306` |

## Map of42 recipes

Table35B7h–365Fh:42×4 bytes, `WORD source; WORD length`. Additional signed words365Fh,3663h,3667h,366Bh are read by CPU-specific generator paths and are protected too. Consumers include5:1243,1636,175B and0FA9. Destinations vary with ES:EDI/DI and generation state.

Profile columns are copies/qualified executed entries, not cycles or every instruction in a recipe. Am386 R2 matrix counts are partial because phase4 did not complete. Zero means unobserved in this workload, not unreachable code.

| Recipe | Descriptor | Source | Bytes | ISA | R2 Am386 copies/entries | R2 DLC copies/entries |
|---|---|---|---:|---|---:|---:|
| 0 | `35B7` | `33DD` | 6 | 386 | 125/9626 | 352/29959 |
| 1 | `35BB` | `33DD` | 8 | 386 | 7/651 | 7/651 |
| 2 | `35BF` | `34D7` | 12 | 386 | 14/434 | 0/0 |
| 3 | `35C3` | `34EF` | 7 | BSWAP | 0/0 | 16/466 |
| 4 | `35C7` | `3577` | 5 | 386 | 79/3968 | 105/8832 |
| 5 | `35CB` | `3523` | 13 | 386 | 0/0 | 0/0 |
| 6 | `35CF` | `353D` | 8 | BSWAP | 0/0 | 0/0 |
| 7 | `35D3` | `3581` | 6 | 386 | 4/64 | 19/304 |
| 8 | `35D7` | `34FD` | 12 | 386 | 7/651 | 0/0 |
| 9 | `35DB` | `3515` | 7 | BSWAP | 0/0 | 7/651 |
| 10 | `35DF` | `3577` | 5 | 386 | 0/0 | 0/0 |
| 11 | `35E3` | `354D` | 13 | 386 | 0/0 | 0/0 |
| 12 | `35E7` | `3567` | 8 | BSWAP | 0/0 | 0/0 |
| 13 | `35EB` | `33E5` | 6 | 386 | 0/0 | 1/16 |
| 14 | `35EF` | `33E5` | 8 | 386 | 14/434 | 14/434 |
| 15 | `35F3` | `33ED` | 7 | 386 | 4/64 | 19/304 |
| 16 | `35F7` | `33ED` | 9 | 386 | 0/0 | 1/16 |
| 17 | `35FB` | `3698` | 6 | 386 | 0/0 | 0/0 |
| 18 | `35FF` | `3698` | 8 | 386 | 0/0 | 0/0 |
| 19 | `3603` | `34E3` | 12 | 386 | 0/0 | 0/0 |
| 20 | `3607` | `34F6` | 7 | BSWAP | 0/0 | 0/0 |
| 21 | `360B` | `357C` | 5 | 386 | 0/0 | 0/0 |
| 22 | `360F` | `3530` | 13 | 386 | 0/0 | 0/0 |
| 23 | `3613` | `3545` | 8 | BSWAP | 0/0 | 0/0 |
| 24 | `3617` | `3587` | 6 | 386 | 0/0 | 0/0 |
| 25 | `361B` | `3509` | 12 | 386 | 0/0 | 0/0 |
| 26 | `361F` | `351C` | 7 | BSWAP | 0/0 | 0/0 |
| 27 | `3623` | `357C` | 5 | 386 | 0/0 | 0/0 |
| 28 | `3627` | `355A` | 13 | 386 | 0/0 | 0/0 |
| 29 | `362B` | `356F` | 8 | BSWAP | 0/0 | 0/0 |
| 30 | `362F` | `36A0` | 6 | 386 | 0/0 | 0/0 |
| 31 | `3633` | `36A0` | 8 | 386 | 0/0 | 0/0 |
| 32 | `3637` | `34C0` | 2 | 386 | 0/0 | 0/0 |
| 33 | `363B` | `34C2` | 2 | 386 | 0/0 | 0/0 |
| 34 | `363F` | `33D7` | 3 | 386 | 0/0 | 22/608 |
| 35 | `3643` | `33DA` | 3 | 386 | 0/0 | 0/0 |
| 36 | `3647` | `3351` | 4 | 386 | 0/0 | 8/128 |
| 37 | `364B` | `3363` | 4 | 386 | 0/0 | 0/0 |
| 38 | `364F` | `358D` | 15 | 386 | 0/0 | 0/0 |
| 39 | `3653` | `359C` | 10 | BSWAP | 0/0 | 1/0 |
| 40 | `3657` | `35A6` | 11 | 386 | 21/0 | 0/0 |
| 41 | `365B` | `35B1` | 6 | BSWAP | 0/0 | 22/0 |

Full offsets, bytes, overlaps, references, concrete destinations, run IDs and per-phase coverage: [FE JSON](template-maps/98fe-DIBENG.json), [FE CSV](template-maps/98fe-DIBENG.csv), [SE JSON](template-maps/98se-DIBENG.json), [Me JSON](template-maps/me-DIBENG.json).

## Original generator386 compatibility

Native recipes3,6,9,12,20,23,26,29,39,41 contain BSWAP. Each has an immediately preceding compatible recipe. Loaded code reads KERNEL.#178 `__WINFLAGS`:0825h on Am386 and0829h on Cx486DLC. Bit0004h selects the386 form during generation; there is no per-pixel selector. Two Z3 queries are UNSAT for local selection, including arbitrary previous EAX upper bits. This proves that selection operation, not closure of the entire CFG. Compatible forms have different internal flag effects; isolated equivalence outside the complete generator contract is not claimed.

[Selection proof and ten paired byte sequences](recipe-CPU-selection-proof.json). The intentional historical XBTS probe remains unchanged.

## Graphics tests and limits

| Trial | Completed phases | Copy records / dropped | Generated BSWAP fetches | Generated BSWAP #UD | Valid49-pair report |
|---|---:|---:|---:|---:|---|
| original-am386 | 3/8 | 944 / 0 | 0 | 0 | False |
| original-dlc | 8/8 | 1822 / 0 | 2234 | 0 | True |
| safe-am386 | 3/8 | 944 / 0 | 0 | 0 | False |
| safe-dlc | 8/8 | 1810 / 0 | 2234 | 0 | True |
| progress-original-am386 | 8/8 | 1810 / 0 | 0 | 0 | True |
| progress-original-dlc | 8/8 | 1810 / 0 | 2234 | 0 | True |
| progress-safe-am386 | 8/8 | 1810 / 0 | 0 | 0 | True |
| progress-safe-dlc | 8/8 | 1810 / 0 | 2234 | 0 | True |
| corrected-original-am386 | 8/8 | 1747 / 0 | 0 | 0 | True |
| corrected-original-dlc | 8/8 | 1759 / 0 | 64 | 0 | True |
| corrected-safe-am386 | 8/8 | 1747 / 0 | 0 | 0 | True |
| corrected-safe-dlc | 8/8 | 1747 / 0 | 64 | 0 | True |
| blocks-original-am386 | 8/8 | 1747 / 0 | 0 | 0 | True |
| blocks-original-dlc | 8/8 | 1759 / 0 | 64 | 0 | True |
| frequency-original-am386 | 8/8 | 6387 / 0 | 0 | 0 | True |

The earlier test completed8/8 phases on originalDLC, repairedDLC and repairedAm386, with no API errors or #GP0935. Installed module,640×480×8 depth and real DIBENG entries are qualified using post-fixup fingerprints. The extension adds49 conversions among1/4/8/16RGB555/16RGB565/24/32bpp plus mirrored StretchBlt, with a fixed DWORD pattern, two pixels and canonical hash. This is not an exhaustive pattern matrix or prolonged stability test.

Exact outcomes and differing rows: [recipe-runtime-comparison.json](recipe-runtime-comparison.json). Pending/invalid instrumentation outcomes are not reclassified as Windows failures. SE has no installed disk; SE/Me validation here is structural, not an invented boot test. No cycle savings or Windows speedup are claimed for this repair.

## Space certification and generalization

Protected union per system: 98fe: 3248 bytes / 73 additional read-copy ranges, 98se: 3248 bytes / 73 additional read-copy ranges, me: 3248 bytes / 73 additional read-copy ranges. These include reads not represented in the42 descriptors. FE observations transfer conservatively to byte-identical SE/Me source spans, not as runtime coverage.

The integer allocator requires control, relocations, reads/copies and exception ownership closure. 609 legacy bytes require the new read/copy certificate. New bytes reused:0; new helpers reintegrated:0. Code checksums, data reads, copy sources and generated-code destinations block reuse, even without a branch into the region. Old maps remain unchanged;64 private overlays carry the additional policy.

Tests:18 protected-byte regressions,5 space-reference regressions,4 integer-allocation regressions and6 detector regressions. The source-bound constructor veto rejects changed table, recipe, CPU-adjustment and observed-copy bytes. A genuinely adapted generator requires a separate full-contract certificate; no unchecked override exists.

Read-only cross-project detector: {"paths": 578, "unique_modules": 156, "findings": {"rooted_rep_copy_consumer": 16729, "packed_recipe_table_candidate": 187, "rooted_CS_relative_code_read": 547, "PE_VA_length_pair_candidate": 5815, "rooted_absolute_code_read": 13369}, "new_automatically_certified_generators": 0}. [Full inventory and explicit scope](graphics-template-inventory.json). NE WORD tables, PE pointer/length pairs, entry/export-rooted REP-copy consumers and explicit code reads are separate evidence categories. Structural matches are not certified generators. Indirect CFG closure and non-priority module expansion remain pending. No other OS binaries were changed.

## Reproduction and regressions

Rebuild with Python3.14:

```powershell
Set-Location C:\Users\user\Downloads\386-direct-kernel-lab\r10b-sign-hybrid-audit\source
python -X utf8 ne_template_checks.py
python -X utf8 template_region_audit.py
python -X utf8 merge_recipe_profiles.py
python -X utf8 extend_template_certificates.py
python -X utf8 win9x-r3-native-template-safe.py
python -X utf8 template_space_overlay.py
python -X utf8 template_aware_allocator.py
python -X utf8 test_graphics_template_inventory.py
```

The first two commands deliberately regenerate base certificates/maps; run the merge and extension afterwards to restore additional observed-copy protection before rebuilding. Build outputs stay under `build-template-safe-ne/native`; prior binaries, retired helpers and ISO references are retained. Exact source history and SHA-256 records remain available.

For byte-exact ISO rollback/regeneration use the immutable recovery package. From `C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203`:

```powershell
python -X utf8 recover_iso.py list
python -X utf8 recover_iso.py verify --release windows-98-fe-386-isa-r6e-experimental
python -X utf8 recover_iso.py restore --release windows-98-fe-386-isa-r6e-experimental --output C:\Users\user\Downloads\98FE-R6e-restored.iso
Get-FileHash C:\Users\user\Downloads\98FE-R6e-restored.iso -Algorithm SHA256
```

Use release IDs `windows-98-se-386-isa-r6e-experimental` or `windows-me-386-isa-r6e-experimental` and a distinct NEW output path for SE/Me. `verify` verifies the recovery manifest/payload reconstruction; compare the restored file hash with that manifest too. The tool refuses to overwrite an existing output. The current repair is not integrated into an ISO while extended graphics comparisons remain unresolved.

Further evidence: [fastload](FASTLOAD-EN.md), [memory differential](MEMORY-EN.md), [runtime segment/fixup analysis](NE-template-runtime-analysis.json), [protected registry](protected-template-registry.json), [preservation hashes](preservation-verification-final.json).
