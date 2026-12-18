# Windows 98 FE instruction and offset history

Each numbered entry is linked to an exact source manifest and JSON position. Records span different revisions and may overlap. They are not additive counts of original instructions. The complete bytes, original/new helper bodies, checks and hashes are in instructions-offsets.json.

## Record 1

CPUID selector v1 superseded — W98SETUP.BIN. Addresses: `{"entry_rva": 7731, "guard_rva": 29936, "native_rva": 30096, "fallback_rva": 30128, "resume_rva": 7736}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[0, "sites", 0]`.

guard_hex: `9cf606e6570274049de994009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb456661669deb5f`
native_hex: `f606e65706e9a0a8`

## Record 4

CPUID selector v1 superseded — SYSDM.CPL. Addresses: `{"entry_rva": 4424, "guard_rva": 45296, "native_rva": 45456, "fallback_rva": 45488, "resume_rva": 4428}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[3, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb526661669deb6c`
native_hex: `0f84be60e9b55f`

## Record 5

CPUID selector v1 superseded — SYSDM.CPL. Addresses: `{"entry_rva": 5286, "guard_rva": 45504, "native_rva": 45664, "fallback_rva": 45696, "resume_rva": 5290}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[3, "sites", 1]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb526661669deb6c`
native_hex: `0f84ee5fe94362`

## Record 107

CPUID selector v2 — W98SETUP.BIN. Addresses: `{"entry_rva": 7731, "guard_rva": 29936, "native_rva": 30160, "fallback_rva": 30192, "resume_rva": 7736}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[0, "sites", 0]`.

guard_hex: `9cf606e6570274049de9d4009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb556661669deb6f`
native_hex: `f606e65706e960a8`

## Record 110

CPUID selector v2 — SYSDM.CPL. Addresses: `{"entry_rva": 4424, "guard_rva": 45296, "native_rva": 45520, "fallback_rva": 45552, "resume_rva": 4428}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[3, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb626661669deb7c`
native_hex: `0f847e60e9755f`

## Record 111

CPUID selector v2 — SYSDM.CPL. Addresses: `{"entry_rva": 5286, "guard_rva": 45568, "native_rva": 45792, "fallback_rva": 45824, "resume_rva": 5290}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[3, "sites", 1]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb626661669deb7c`
native_hex: `0f846e5fe9c361`

## Record 213

R2 — acpi.sys. Addresses: `{"entry_rva": 9330, "guard_rva": 83040, "native_rva": 83168, "fallback_rva": 79600, "resume_rva": 9341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[0, "sites", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff2ffff`
native_hex: `8bd083e2fcf00fb1110f85f1ffffffe989dffeff`

## Record 214

R2 — acpi.sys. Addresses: `{"rva": 9330}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[0, "new_changes", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
fallback_hex: `9cfa8b0189c283e2fcf08321fc39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de95dedfeff`

## Record 215

R2 — 1394bus.sys. Addresses: `{"entry_rva": 1078, "guard_rva": 36928, "native_rva": 37056, "fallback_rva": 32672, "resume_rva": 1086}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 0]`.

original_span: `0fc88987d80e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffeeffff`
native_hex: `0fc88987d80e0000e97173ffff`

## Record 216

R2 — 1394bus.sys. Addresses: `{"entry_rva": 1103, "guard_rva": 37072, "native_rva": 37200, "fallback_rva": 32704, "resume_rva": 1111}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 1]`.

original_span: `0fc88987dc0e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98feeffff`
native_hex: `0fc88987dc0e0000e9fa72ffff`

## Record 217

R2 — 1394bus.sys. Addresses: `{"entry_rva": 1150, "guard_rva": 37216, "native_rva": 37344, "fallback_rva": 32736, "resume_rva": 1155}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 2]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91feeffff`
native_hex: `0fc8894508e99972ffff`

## Record 218

R2 — 1394bus.sys. Addresses: `{"entry_rva": 1958, "guard_rva": 37360, "native_rva": 37488, "fallback_rva": 32768, "resume_rva": 1963}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 3]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afedffff`
native_hex: `0fc889460ce93175ffff`

## Record 219

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2077, "guard_rva": 37504, "native_rva": 37632, "fallback_rva": 32800, "resume_rva": 2082}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 4]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fedffff`
native_hex: `0fc8894610e91875ffff`

## Record 220

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2908, "guard_rva": 37648, "native_rva": 37776, "fallback_rva": 32832, "resume_rva": 2913}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 5]`.

original_span: `0fc88b4e30`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfecffff`
native_hex: `0fc88b4e30e9c777ffff`

## Record 221

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2939, "guard_rva": 37792, "native_rva": 37920, "fallback_rva": 32864, "resume_rva": 2946}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 6]`.

original_span: `0fc825ffff0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fecffff`
native_hex: `0fc825ffff0000e95677ffff`

## Record 222

R2 — 1394bus.sys. Addresses: `{"entry_rva": 3114, "guard_rva": 37936, "native_rva": 38064, "fallback_rva": 32896, "resume_rva": 3119}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 7]`.

original_span: `0fc88b7e3c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efebffff`
native_hex: `0fc88b7e3ce97577ffff`

## Record 223

R2 — 1394bus.sys. Addresses: `{"entry_rva": 5084, "guard_rva": 38080, "native_rva": 38208, "fallback_rva": 32928, "resume_rva": 5089}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 8]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97febffff`
native_hex: `0fc8894508e9977effff`

## Record 224

R2 — 1394bus.sys. Addresses: `{"entry_rva": 5198, "guard_rva": 38224, "native_rva": 38352, "fallback_rva": 32960, "resume_rva": 5203}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 9]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90febffff`
native_hex: `0fc8894508e9797effff`

## Record 225

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6516, "guard_rva": 38368, "native_rva": 38496, "fallback_rva": 32992, "resume_rva": 6524}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 10]`.

original_span: `0fc8898574ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99feaffff`
native_hex: `0fc8898574ffffffe90f83ffff`

## Record 226

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6536, "guard_rva": 38512, "native_rva": 38640, "fallback_rva": 33024, "resume_rva": 6544}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 11]`.

original_span: `0fc8898578ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92feaffff`
native_hex: `0fc8898578ffffffe99382ffff`

## Record 227

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6556, "guard_rva": 38656, "native_rva": 38784, "fallback_rva": 33056, "resume_rva": 6564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 12]`.

original_span: `0fc889857cffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe9ffff`
native_hex: `0fc889857cffffffe91782ffff`

## Record 228

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6576, "guard_rva": 38800, "native_rva": 38928, "fallback_rva": 33088, "resume_rva": 6581}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 13]`.

original_span: `0fc8894580`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe9ffff`
native_hex: `0fc8894580e99b81ffff`

## Record 229

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7209, "guard_rva": 38944, "native_rva": 39072, "fallback_rva": 33120, "resume_rva": 7214}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 14]`.

original_span: `0fc88945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe8ffff`
native_hex: `0fc88945f0e98483ffff`

## Record 230

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7217, "guard_rva": 39088, "native_rva": 39216, "fallback_rva": 33152, "resume_rva": 7222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 15]`.

original_span: `0fc88945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe8ffff`
native_hex: `0fc88945f4e9fc82ffff`

## Record 231

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7225, "guard_rva": 39232, "native_rva": 39360, "fallback_rva": 33184, "resume_rva": 7232}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 16]`.

original_span: `0fc88bc8894da4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe7ffff`
native_hex: `0fc88bc8894da4e97482ffff`

## Record 232

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7265, "guard_rva": 39376, "native_rva": 39504, "fallback_rva": 33216, "resume_rva": 7270}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 17]`.

original_span: `0fc83945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe7ffff`
native_hex: `0fc83945f0e90c82ffff`

## Record 233

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7275, "guard_rva": 39520, "native_rva": 39648, "fallback_rva": 33248, "resume_rva": 7280}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 18]`.

original_span: `0fc83945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe7ffff`
native_hex: `0fc83945f4e98681ffff`

## Record 234

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7301, "guard_rva": 39664, "native_rva": 39792, "fallback_rva": 33280, "resume_rva": 7306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 19]`.

original_span: `0fc88945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe6ffff`
native_hex: `0fc88945f0e91081ffff`

## Record 235

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7309, "guard_rva": 39808, "native_rva": 39936, "fallback_rva": 33312, "resume_rva": 7314}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 20]`.

original_span: `0fc88945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe6ffff`
native_hex: `0fc88945f4e98880ffff`

## Record 236

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7354, "guard_rva": 39952, "native_rva": 40080, "fallback_rva": 33344, "resume_rva": 7361}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 21]`.

original_span: `0fc88bc88b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe5ffff`
native_hex: `0fc88bc88b430ce92580ffff`

## Record 237

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7370, "guard_rva": 40096, "native_rva": 40224, "fallback_rva": 33376, "resume_rva": 7376}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 22]`.

original_span: `0fc803c18902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe5ffff`
native_hex: `0fc803c18902e9a57fffff`

## Record 238

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7420, "guard_rva": 40240, "native_rva": 40368, "fallback_rva": 33408, "resume_rva": 7427}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 23]`.

original_span: `0fc88bf08b4594`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe4ffff`
native_hex: `0fc88bf08b4594e9477fffff`

## Record 239

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7445, "guard_rva": 40384, "native_rva": 40512, "fallback_rva": 33440, "resume_rva": 7452}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 24]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe4ffff`
native_hex: `0fc88bf08b430ce9d07effff`

## Record 240

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7464, "guard_rva": 40528, "native_rva": 40656, "fallback_rva": 33472, "resume_rva": 7470}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 25]`.

original_span: `0fc803c68902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe4ffff`
native_hex: `0fc803c68902e9537effff`

## Record 241

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7498, "guard_rva": 40672, "native_rva": 40800, "fallback_rva": 33504, "resume_rva": 7505}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 26]`.

original_span: `0fc88bf08b4594`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe3ffff`
native_hex: `0fc88bf08b4594e9e57dffff`

## Record 242

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7519, "guard_rva": 40816, "native_rva": 40944, "fallback_rva": 33536, "resume_rva": 7526}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 27]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe3ffff`
native_hex: `0fc88bf08b430ce96a7dffff`

## Record 243

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7538, "guard_rva": 40960, "native_rva": 41088, "fallback_rva": 33568, "resume_rva": 7545}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 28]`.

original_span: `0fc803c689450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe2ffff`
native_hex: `0fc803c689450ce9ed7cffff`

## Record 244

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8292, "guard_rva": 41104, "native_rva": 41232, "fallback_rva": 33600, "resume_rva": 8297}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 29]`.

original_span: `0fc83945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe2ffff`
native_hex: `0fc83945f0e94f7fffff`

## Record 245

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8306, "guard_rva": 41248, "native_rva": 41376, "fallback_rva": 33632, "resume_rva": 8311}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 30]`.

original_span: `0fc83945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe1ffff`
native_hex: `0fc83945f4e9cd7effff`

## Record 246

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11241, "guard_rva": 41392, "native_rva": 41520, "fallback_rva": 33664, "resume_rva": 11251}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 31]`.

original_span: `0fc88bcf8986dc0e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe1ffff`
native_hex: `0fc88bcf8986dc0e0000e9b489ffff`

## Record 247

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11320, "guard_rva": 41536, "native_rva": 41664, "fallback_rva": 33696, "resume_rva": 11328}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 32]`.

original_span: `0fc88986dc0e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe0ffff`
native_hex: `0fc88986dc0e0000e97389ffff`

## Record 248

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11564, "guard_rva": 41680, "native_rva": 41808, "fallback_rva": 33728, "resume_rva": 11572}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 33]`.

original_span: `0fc88986e00e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe0ffff`
native_hex: `0fc88986e00e0000e9d789ffff`

## Record 249

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11646, "guard_rva": 41824, "native_rva": 41952, "fallback_rva": 33760, "resume_rva": 11654}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 34]`.

original_span: `0fc88986e00e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe0ffff`
native_hex: `0fc88986e00e0000e99989ffff`

## Record 250

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11718, "guard_rva": 41968, "native_rva": 42096, "fallback_rva": 33792, "resume_rva": 11726}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 35]`.

original_span: `0fc88981dc0e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdfffff`
native_hex: `0fc88981dc0e0000e95189ffff`

## Record 251

R2 — 1394bus.sys. Addresses: `{"entry_rva": 15829, "guard_rva": 42112, "native_rva": 42240, "fallback_rva": 33824, "resume_rva": 15836}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 36]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdfffff`
native_hex: `0fc8a900000080e9d098ffff`

## Record 252

R2 — 1394bus.sys. Addresses: `{"entry_rva": 16662, "guard_rva": 42256, "native_rva": 42384, "fallback_rva": 33856, "resume_rva": 16667}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 37]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdeffff`
native_hex: `0fc8894508e9819bffff`

## Record 253

R2 — 1394bus.sys. Addresses: `{"entry_rva": 16717, "guard_rva": 42400, "native_rva": 42528, "fallback_rva": 33888, "resume_rva": 16722}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 38]`.

original_span: `0fc88d4dc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdeffff`
native_hex: `0fc88d4dc8e9289bffff`

## Record 254

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17342, "guard_rva": 42544, "native_rva": 42672, "fallback_rva": 33920, "resume_rva": 17347}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 39]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efddffff`
native_hex: `0fc8894508e9099dffff`

## Record 255

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17397, "guard_rva": 42688, "native_rva": 42816, "fallback_rva": 33952, "resume_rva": 17402}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 40]`.

original_span: `0fc88d4dc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fddffff`
native_hex: `0fc88d4dc8e9b09cffff`

## Record 256

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17717, "guard_rva": 42832, "native_rva": 42960, "fallback_rva": 33984, "resume_rva": 17724}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 41]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fddffff`
native_hex: `0fc8a900000080e9609dffff`

## Record 257

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17852, "guard_rva": 42976, "native_rva": 43104, "fallback_rva": 34016, "resume_rva": 17859}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 42]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdcffff`
native_hex: `0fc8a900000080e9579dffff`

## Record 258

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18135, "guard_rva": 43120, "native_rva": 43248, "fallback_rva": 34048, "resume_rva": 18141}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 43]`.

original_span: `0fc8834de4ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdcffff`
native_hex: `0fc8834de4ffe9e29dffff`

## Record 259

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18180, "guard_rva": 43264, "native_rva": 43392, "fallback_rva": 34080, "resume_rva": 18185}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 44]`.

original_span: `0fc88b4118`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdbffff`
native_hex: `0fc88b4118e97f9dffff`

## Record 260

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18194, "guard_rva": 43408, "native_rva": 43536, "fallback_rva": 34112, "resume_rva": 18201}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 45]`.

original_span: `0fc8a900000040`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdbffff`
native_hex: `0fc8a900000040e9fd9cffff`

## Record 261

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18607, "guard_rva": 43552, "native_rva": 43680, "fallback_rva": 34144, "resume_rva": 18612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 46]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdaffff`
native_hex: `0fc8894508e90a9effff`

## Record 262

R2 — 1394bus.sys. Addresses: `{"entry_rva": 19587, "guard_rva": 43696, "native_rva": 43824, "fallback_rva": 34176, "resume_rva": 19592}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 47]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdaffff`
native_hex: `0fc8894508e94ea1ffff`

## Record 263

R2 — 1394bus.sys. Addresses: `{"entry_rva": 19613, "guard_rva": 43840, "native_rva": 43968, "fallback_rva": 34208, "resume_rva": 19618}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 48]`.

original_span: `0fc88b4d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd9ffff`
native_hex: `0fc88b4d0ce9d8a0ffff`

## Record 264

R2 — 1394bus.sys. Addresses: `{"entry_rva": 20075, "guard_rva": 43984, "native_rva": 44112, "fallback_rva": 34240, "resume_rva": 20080}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 49]`.

original_span: `0fc88b4f54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd9ffff`
native_hex: `0fc88b4f54e916a2ffff`

## Record 265

R2 — 1394bus.sys. Addresses: `{"entry_rva": 20205, "guard_rva": 44128, "native_rva": 44256, "fallback_rva": 34272, "resume_rva": 20210}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 50]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd9ffff`
native_hex: `0fc88945f8e908a2ffff`

## Record 266

R2 — 1394bus.sys. Addresses: `{"entry_rva": 20529, "guard_rva": 44272, "native_rva": 44400, "fallback_rva": 34304, "resume_rva": 20534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 51]`.

original_span: `0fc88d0482`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd8ffff`
native_hex: `0fc88d0482e9bca2ffff`

## Record 267

R2 — 1394bus.sys. Addresses: `{"entry_rva": 20717, "guard_rva": 44416, "native_rva": 44544, "fallback_rva": 34336, "resume_rva": 20722}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 52]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd8ffff`
native_hex: `0fc88945f8e9e8a2ffff`

## Record 268

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21065, "guard_rva": 44560, "native_rva": 44688, "fallback_rva": 34368, "resume_rva": 21070}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 53]`.

original_span: `0fc88d0481`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd7ffff`
native_hex: `0fc88d0481e9b4a3ffff`

## Record 269

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21215, "guard_rva": 44704, "native_rva": 44832, "fallback_rva": 34400, "resume_rva": 21220}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 54]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd7ffff`
native_hex: `0fc88945f8e9baa3ffff`

## Record 270

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21561, "guard_rva": 44848, "native_rva": 44976, "fallback_rva": 34432, "resume_rva": 21566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 55]`.

original_span: `0fc88b4dd8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd6ffff`
native_hex: `0fc88b4dd8e984a4ffff`

## Record 271

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21714, "guard_rva": 44992, "native_rva": 45120, "fallback_rva": 34464, "resume_rva": 21719}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 56]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd6ffff`
native_hex: `0fc88945f8e98da4ffff`

## Record 272

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23039, "guard_rva": 45136, "native_rva": 45264, "fallback_rva": 34496, "resume_rva": 23047}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 57]`.

original_span: `0fc88b1dc4340100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd6ffff`
native_hex: `0fc88b1dc4340100e92aa9ffff`

## Record 273

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23318, "guard_rva": 45280, "native_rva": 45408, "fallback_rva": 34528, "resume_rva": 23323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 58]`.

original_span: `0fc8394604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd5ffff`
native_hex: `0fc8394604e9b1a9ffff`

## Record 274

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23600, "guard_rva": 45424, "native_rva": 45552, "fallback_rva": 34560, "resume_rva": 23607}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 59]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd5ffff`
native_hex: `0fc8890183c104e93baaffff`

## Record 275

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23624, "guard_rva": 45568, "native_rva": 45696, "fallback_rva": 34592, "resume_rva": 23631}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 60]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd4ffff`
native_hex: `0fc8890183c104e9c3a9ffff`

## Record 276

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23668, "guard_rva": 45712, "native_rva": 45840, "fallback_rva": 34624, "resume_rva": 23673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 61]`.

original_span: `0fc88b7944`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd4ffff`
native_hex: `0fc88b7944e95fa9ffff`

## Record 277

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23699, "guard_rva": 45856, "native_rva": 45984, "fallback_rva": 34656, "resume_rva": 23704}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 62]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd3ffff`
native_hex: `0fc88945fce9eea8ffff`

## Record 278

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23725, "guard_rva": 46000, "native_rva": 46128, "fallback_rva": 34688, "resume_rva": 23730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 63]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd3ffff`
native_hex: `0fc8894664e978a8ffff`

## Record 279

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23739, "guard_rva": 46144, "native_rva": 46272, "fallback_rva": 34720, "resume_rva": 23744}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 64]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd2ffff`
native_hex: `0fc88945fce9f6a7ffff`

## Record 280

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23765, "guard_rva": 46288, "native_rva": 46416, "fallback_rva": 34752, "resume_rva": 23770}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 65]`.

original_span: `0fc8894640`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd2ffff`
native_hex: `0fc8894640e980a7ffff`

## Record 281

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23779, "guard_rva": 46432, "native_rva": 46560, "fallback_rva": 34784, "resume_rva": 23784}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 66]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd2ffff`
native_hex: `0fc88945fce9fea6ffff`

## Record 282

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23805, "guard_rva": 46576, "native_rva": 46704, "fallback_rva": 34816, "resume_rva": 23810}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 67]`.

original_span: `0fc8894634`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd1ffff`
native_hex: `0fc8894634e988a6ffff`

## Record 283

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23819, "guard_rva": 46720, "native_rva": 46848, "fallback_rva": 34848, "resume_rva": 23824}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 68]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd1ffff`
native_hex: `0fc88945fce906a6ffff`

## Record 284

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23845, "guard_rva": 46864, "native_rva": 46992, "fallback_rva": 34880, "resume_rva": 23850}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 69]`.

original_span: `0fc8894624`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd0ffff`
native_hex: `0fc8894624e990a5ffff`

## Record 285

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23859, "guard_rva": 47008, "native_rva": 47136, "fallback_rva": 34912, "resume_rva": 23864}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 70]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd0ffff`
native_hex: `0fc88945fce90ea5ffff`

## Record 286

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23885, "guard_rva": 47152, "native_rva": 47280, "fallback_rva": 34944, "resume_rva": 23890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 71]`.

original_span: `0fc88b7d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efcfffff`
native_hex: `0fc88b7d08e998a4ffff`

## Record 287

R2 — 1394bus.sys. Addresses: `{"entry_rva": 24063, "guard_rva": 47296, "native_rva": 47424, "fallback_rva": 34976, "resume_rva": 24070}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 72]`.

original_span: `0fc86857646d20`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fcfffff`
native_hex: `0fc86857646d20e9baa4ffff`

## Record 288

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25209, "guard_rva": 47440, "native_rva": 47568, "fallback_rva": 35008, "resume_rva": 25215}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 73]`.

original_span: `0fc833d28bc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fcfffff`
native_hex: `0fc833d28bc8e9a4a8ffff`

## Record 289

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25532, "guard_rva": 47584, "native_rva": 47712, "fallback_rva": 35040, "resume_rva": 25542}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 74]`.

original_span: `0fc833d289835c030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fceffff`
native_hex: `0fc833d289835c030000e957a9ffff`

## Record 290

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25653, "guard_rva": 47728, "native_rva": 47856, "fallback_rva": 35072, "resume_rva": 25658}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 75]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fceffff`
native_hex: `0fc889466ce940a9ffff`

## Record 291

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25926, "guard_rva": 47872, "native_rva": 48000, "fallback_rva": 35104, "resume_rva": 25931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 76]`.

original_span: `0fc88b4de8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfcdffff`
native_hex: `0fc88b4de8e9c1a9ffff`

## Record 292

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26063, "guard_rva": 48016, "native_rva": 48144, "fallback_rva": 35136, "resume_rva": 26071}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 77]`.

original_span: `0fc8898360030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fcdffff`
native_hex: `0fc8898360030000e9baa9ffff`

## Record 293

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26083, "guard_rva": 48160, "native_rva": 48288, "fallback_rva": 35168, "resume_rva": 26088}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 78]`.

original_span: `0fc88b750c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfccffff`
native_hex: `0fc88b750ce93ea9ffff`

## Record 294

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26588, "guard_rva": 48304, "native_rva": 48432, "fallback_rva": 35200, "resume_rva": 26596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 79]`.

original_span: `0fc8898360030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fccffff`
native_hex: `0fc8898360030000e9a7aaffff`

## Record 295

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26608, "guard_rva": 48448, "native_rva": 48576, "fallback_rva": 35232, "resume_rva": 26616}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 80]`.

original_span: `0fc8898364030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffcbffff`
native_hex: `0fc8898364030000e92baaffff`

## Record 296

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26794, "guard_rva": 48592, "native_rva": 48720, "fallback_rva": 35264, "resume_rva": 26800}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 81]`.

original_span: `0fc8837d0c1f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fcbffff`
native_hex: `0fc8837d0c1fe955aaffff`

## Record 297

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26834, "guard_rva": 48736, "native_rva": 48864, "fallback_rva": 35296, "resume_rva": 26839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 82]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fcbffff`
native_hex: `0fc889466ce9eda9ffff`

## Record 298

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27161, "guard_rva": 48880, "native_rva": 49008, "fallback_rva": 35328, "resume_rva": 27166}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 83]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afcaffff`
native_hex: `0fc889466ce9a4aaffff`

## Record 299

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27201, "guard_rva": 49024, "native_rva": 49152, "fallback_rva": 35360, "resume_rva": 27206}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 84]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fcaffff`
native_hex: `0fc889466ce93caaffff`

## Record 300

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27348, "guard_rva": 49168, "native_rva": 49296, "fallback_rva": 35392, "resume_rva": 27355}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 85]`.

original_span: `0fc889018b4d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfc9ffff`
native_hex: `0fc889018b4d0ce93faaffff`

## Record 301

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27437, "guard_rva": 49312, "native_rva": 49440, "fallback_rva": 35424, "resume_rva": 27444}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 86]`.

original_span: `0fc889018b4d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fc9ffff`
native_hex: `0fc889018b4d0ce908aaffff`

## Record 302

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27552, "guard_rva": 49456, "native_rva": 49584, "fallback_rva": 35456, "resume_rva": 27557}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 87]`.

original_span: `0fc8894750`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efc8ffff`
native_hex: `0fc8894750e9eba9ffff`

## Record 303

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28043, "guard_rva": 49600, "native_rva": 49728, "fallback_rva": 35488, "resume_rva": 28048}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 88]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fc8ffff`
native_hex: `0fc88b4dfce946abffff`

## Record 304

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28122, "guard_rva": 49744, "native_rva": 49872, "fallback_rva": 35520, "resume_rva": 28128}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 89]`.

original_span: `0fc85689466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fc8ffff`
native_hex: `0fc85689466ce905abffff`

## Record 305

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28648, "guard_rva": 49888, "native_rva": 50016, "fallback_rva": 35552, "resume_rva": 28656}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 90]`.

original_span: `0fc88d9f60030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fc7ffff`
native_hex: `0fc88d9f60030000e983acffff`

## Record 306

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28670, "guard_rva": 50032, "native_rva": 50160, "fallback_rva": 35584, "resume_rva": 28678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 91]`.

original_span: `0fc8898764030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fc7ffff`
native_hex: `0fc8898764030000e909acffff`

## Record 307

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29270, "guard_rva": 50176, "native_rva": 50304, "fallback_rva": 35616, "resume_rva": 29278}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 92]`.

original_span: `0fc88d8f60030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfc6ffff`
native_hex: `0fc88d8f60030000e9d1adffff`

## Record 308

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29292, "guard_rva": 50320, "native_rva": 50448, "fallback_rva": 35648, "resume_rva": 29300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 93]`.

original_span: `0fc8898764030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fc6ffff`
native_hex: `0fc8898764030000e957adffff`

## Record 309

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29323, "guard_rva": 50464, "native_rva": 50592, "fallback_rva": 35680, "resume_rva": 29333}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 94]`.

original_span: `0fc833d289875c030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfc5ffff`
native_hex: `0fc833d289875c030000e9e6acffff`

## Record 310

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29496, "guard_rva": 50608, "native_rva": 50736, "fallback_rva": 35712, "resume_rva": 29503}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 95]`.

original_span: `0fc833d28b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fc5ffff`
native_hex: `0fc833d28b4d14e903adffff`

## Record 311

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29718, "guard_rva": 50752, "native_rva": 50880, "fallback_rva": 35744, "resume_rva": 29725}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 96]`.

original_span: `0fc889018b4d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffc4ffff`
native_hex: `0fc889018b4d0ce951adffff`

## Record 312

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29734, "guard_rva": 50896, "native_rva": 51024, "fallback_rva": 35776, "resume_rva": 29742}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 97]`.

original_span: `0fc88b3dd8340100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fc4ffff`
native_hex: `0fc88b3dd8340100e9d1acffff`

## Record 313

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30172, "guard_rva": 51040, "native_rva": 51168, "fallback_rva": 35808, "resume_rva": 30180}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 98]`.

original_span: `0fc88d8f5c030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fc4ffff`
native_hex: `0fc88d8f5c030000e9f7adffff`

## Record 314

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30288, "guard_rva": 51184, "native_rva": 51312, "fallback_rva": 35840, "resume_rva": 30293}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "sites", 99]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afc3ffff`
native_hex: `0fc889466ce9dbadffff`

## Record 315

R2 — 1394bus.sys. Addresses: `{"rva": 1078}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 0]`.

original_span: `0fc88987d80e0000`
fallback_hex: `9c86e0c1c01086e09d8987d80e0000e98a84ffff`

## Record 316

R2 — 1394bus.sys. Addresses: `{"rva": 1103}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 1]`.

original_span: `0fc88987dc0e0000`
fallback_hex: `9c86e0c1c01086e09d8987dc0e0000e98384ffff`

## Record 317

R2 — 1394bus.sys. Addresses: `{"rva": 1150}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 2]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e99284ffff`

## Record 318

R2 — 1394bus.sys. Addresses: `{"rva": 1958}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 3]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce99a87ffff`

## Record 319

R2 — 1394bus.sys. Addresses: `{"rva": 2077}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 4]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e9f187ffff`

## Record 320

R2 — 1394bus.sys. Addresses: `{"rva": 2908}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 5]`.

original_span: `0fc88b4e30`
fallback_hex: `9c86e0c1c01086e09d8b4e30e9108bffff`

## Record 321

R2 — 1394bus.sys. Addresses: `{"rva": 2939}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 6]`.

original_span: `0fc825ffff0000`
fallback_hex: `9c86e0c1c01086e09d25ffff0000e90f8bffff`

## Record 322

R2 — 1394bus.sys. Addresses: `{"rva": 3114}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 7]`.

original_span: `0fc88b7e3c`
fallback_hex: `9c86e0c1c01086e09d8b7e3ce99e8bffff`

## Record 323

R2 — 1394bus.sys. Addresses: `{"rva": 5084}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 8]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e93093ffff`

## Record 324

R2 — 1394bus.sys. Addresses: `{"rva": 5198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 9]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e98293ffff`

## Record 325

R2 — 1394bus.sys. Addresses: `{"rva": 6516}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 10]`.

original_span: `0fc8898574ffffff`
fallback_hex: `9c86e0c1c01086e09d898574ffffffe98898ffff`

## Record 326

R2 — 1394bus.sys. Addresses: `{"rva": 6536}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 11]`.

original_span: `0fc8898578ffffff`
fallback_hex: `9c86e0c1c01086e09d898578ffffffe97c98ffff`

## Record 327

R2 — 1394bus.sys. Addresses: `{"rva": 6556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 12]`.

original_span: `0fc889857cffffff`
fallback_hex: `9c86e0c1c01086e09d89857cffffffe97098ffff`

## Record 328

R2 — 1394bus.sys. Addresses: `{"rva": 6576}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 13]`.

original_span: `0fc8894580`
fallback_hex: `9c86e0c1c01086e09d894580e96498ffff`

## Record 329

R2 — 1394bus.sys. Addresses: `{"rva": 7209}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 14]`.

original_span: `0fc88945f0`
fallback_hex: `9c86e0c1c01086e09d8945f0e9bd9affff`

## Record 330

R2 — 1394bus.sys. Addresses: `{"rva": 7217}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 15]`.

original_span: `0fc88945f4`
fallback_hex: `9c86e0c1c01086e09d8945f4e9a59affff`

## Record 331

R2 — 1394bus.sys. Addresses: `{"rva": 7225}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 16]`.

original_span: `0fc88bc8894da4`
fallback_hex: `9c86e0c1c01086e09d8bc8894da4e98d9affff`

## Record 332

R2 — 1394bus.sys. Addresses: `{"rva": 7265}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 17]`.

original_span: `0fc83945f0`
fallback_hex: `9c86e0c1c01086e09d3945f0e9959affff`

## Record 333

R2 — 1394bus.sys. Addresses: `{"rva": 7275}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 18]`.

original_span: `0fc83945f4`
fallback_hex: `9c86e0c1c01086e09d3945f4e97f9affff`

## Record 334

R2 — 1394bus.sys. Addresses: `{"rva": 7301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 19]`.

original_span: `0fc88945f0`
fallback_hex: `9c86e0c1c01086e09d8945f0e9799affff`

## Record 335

R2 — 1394bus.sys. Addresses: `{"rva": 7309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 20]`.

original_span: `0fc88945f4`
fallback_hex: `9c86e0c1c01086e09d8945f4e9619affff`

## Record 336

R2 — 1394bus.sys. Addresses: `{"rva": 7354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 21]`.

original_span: `0fc88bc88b430c`
fallback_hex: `9c86e0c1c01086e09d8bc88b430ce96e9affff`

## Record 337

R2 — 1394bus.sys. Addresses: `{"rva": 7370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 22]`.

original_span: `0fc803c18902`
fallback_hex: `9c86e0c1c01086e09d03c18902e95e9affff`

## Record 338

R2 — 1394bus.sys. Addresses: `{"rva": 7420}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 23]`.

original_span: `0fc88bf08b4594`
fallback_hex: `9c86e0c1c01086e09d8bf08b4594e9709affff`

## Record 339

R2 — 1394bus.sys. Addresses: `{"rva": 7445}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 24]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce9699affff`

## Record 340

R2 — 1394bus.sys. Addresses: `{"rva": 7464}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 25]`.

original_span: `0fc803c68902`
fallback_hex: `9c86e0c1c01086e09d03c68902e95c9affff`

## Record 341

R2 — 1394bus.sys. Addresses: `{"rva": 7498}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 26]`.

original_span: `0fc88bf08b4594`
fallback_hex: `9c86e0c1c01086e09d8bf08b4594e95e9affff`

## Record 342

R2 — 1394bus.sys. Addresses: `{"rva": 7519}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 27]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce9539affff`

## Record 343

R2 — 1394bus.sys. Addresses: `{"rva": 7538}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 28]`.

original_span: `0fc803c689450c`
fallback_hex: `9c86e0c1c01086e09d03c689450ce9469affff`

## Record 344

R2 — 1394bus.sys. Addresses: `{"rva": 8292}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 29]`.

original_span: `0fc83945f0`
fallback_hex: `9c86e0c1c01086e09d3945f0e9189dffff`

## Record 345

R2 — 1394bus.sys. Addresses: `{"rva": 8306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 30]`.

original_span: `0fc83945f4`
fallback_hex: `9c86e0c1c01086e09d3945f4e9069dffff`

## Record 346

R2 — 1394bus.sys. Addresses: `{"rva": 11241}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 31]`.

original_span: `0fc88bcf8986dc0e0000`
fallback_hex: `9c86e0c1c01086e09d8bcf8986dc0e0000e95da8ffff`

## Record 347

R2 — 1394bus.sys. Addresses: `{"rva": 11320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 32]`.

original_span: `0fc88986dc0e0000`
fallback_hex: `9c86e0c1c01086e09d8986dc0e0000e98ca8ffff`

## Record 348

R2 — 1394bus.sys. Addresses: `{"rva": 11564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 33]`.

original_span: `0fc88986e00e0000`
fallback_hex: `9c86e0c1c01086e09d8986e00e0000e960a9ffff`

## Record 349

R2 — 1394bus.sys. Addresses: `{"rva": 11646}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 34]`.

original_span: `0fc88986e00e0000`
fallback_hex: `9c86e0c1c01086e09d8986e00e0000e992a9ffff`

## Record 350

R2 — 1394bus.sys. Addresses: `{"rva": 11718}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 35]`.

original_span: `0fc88981dc0e0000`
fallback_hex: `9c86e0c1c01086e09d8981dc0e0000e9baa9ffff`

## Record 351

R2 — 1394bus.sys. Addresses: `{"rva": 15829}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 36]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9a9b9ffff`

## Record 352

R2 — 1394bus.sys. Addresses: `{"rva": 16662}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 37]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9cabcffff`

## Record 353

R2 — 1394bus.sys. Addresses: `{"rva": 16717}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 38]`.

original_span: `0fc88d4dc8`
fallback_hex: `9c86e0c1c01086e09d8d4dc8e9e1bcffff`

## Record 354

R2 — 1394bus.sys. Addresses: `{"rva": 17342}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 39]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e932bfffff`

## Record 355

R2 — 1394bus.sys. Addresses: `{"rva": 17397}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 40]`.

original_span: `0fc88d4dc8`
fallback_hex: `9c86e0c1c01086e09d8d4dc8e949bfffff`

## Record 356

R2 — 1394bus.sys. Addresses: `{"rva": 17717}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 41]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e969c0ffff`

## Record 357

R2 — 1394bus.sys. Addresses: `{"rva": 17852}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 42]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9d0c0ffff`

## Record 358

R2 — 1394bus.sys. Addresses: `{"rva": 18135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 43]`.

original_span: `0fc8834de4ff`
fallback_hex: `9c86e0c1c01086e09d834de4ffe9cbc1ffff`

## Record 359

R2 — 1394bus.sys. Addresses: `{"rva": 18180}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 44]`.

original_span: `0fc88b4118`
fallback_hex: `9c86e0c1c01086e09d8b4118e9d8c1ffff`

## Record 360

R2 — 1394bus.sys. Addresses: `{"rva": 18194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 45]`.

original_span: `0fc8a900000040`
fallback_hex: `9c86e0c1c01086e09da900000040e9c6c1ffff`

## Record 361

R2 — 1394bus.sys. Addresses: `{"rva": 18607}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 46]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e943c3ffff`

## Record 362

R2 — 1394bus.sys. Addresses: `{"rva": 19587}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 47]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9f7c6ffff`

## Record 363

R2 — 1394bus.sys. Addresses: `{"rva": 19613}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 48]`.

original_span: `0fc88b4d0c`
fallback_hex: `9c86e0c1c01086e09d8b4d0ce9f1c6ffff`

## Record 364

R2 — 1394bus.sys. Addresses: `{"rva": 20075}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 49]`.

original_span: `0fc88b4f54`
fallback_hex: `9c86e0c1c01086e09d8b4f54e99fc8ffff`

## Record 365

R2 — 1394bus.sys. Addresses: `{"rva": 20205}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 50]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e901c9ffff`

## Record 366

R2 — 1394bus.sys. Addresses: `{"rva": 20529}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 51]`.

original_span: `0fc88d0482`
fallback_hex: `9c86e0c1c01086e09d8d0482e925caffff`

## Record 367

R2 — 1394bus.sys. Addresses: `{"rva": 20717}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 52]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e9c1caffff`

## Record 368

R2 — 1394bus.sys. Addresses: `{"rva": 21065}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 53]`.

original_span: `0fc88d0481`
fallback_hex: `9c86e0c1c01086e09d8d0481e9fdcbffff`

## Record 369

R2 — 1394bus.sys. Addresses: `{"rva": 21215}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 54]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e973ccffff`

## Record 370

R2 — 1394bus.sys. Addresses: `{"rva": 21561}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 55]`.

original_span: `0fc88b4dd8`
fallback_hex: `9c86e0c1c01086e09d8b4dd8e9adcdffff`

## Record 371

R2 — 1394bus.sys. Addresses: `{"rva": 21714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 56]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e926ceffff`

## Record 372

R2 — 1394bus.sys. Addresses: `{"rva": 23039}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 57]`.

original_span: `0fc88b1dc4340100`
fallback_hex: `9c86e0c1c01086e09d8b1dc4340100e933d3ffff`

## Record 373

R2 — 1394bus.sys. Addresses: `{"rva": 23318}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 58]`.

original_span: `0fc8394604`
fallback_hex: `9c86e0c1c01086e09d394604e92ad4ffff`

## Record 374

R2 — 1394bus.sys. Addresses: `{"rva": 23600}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 59]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e924d5ffff`

## Record 375

R2 — 1394bus.sys. Addresses: `{"rva": 23624}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 60]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e91cd5ffff`

## Record 376

R2 — 1394bus.sys. Addresses: `{"rva": 23668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 61]`.

original_span: `0fc88b7944`
fallback_hex: `9c86e0c1c01086e09d8b7944e928d5ffff`

## Record 377

R2 — 1394bus.sys. Addresses: `{"rva": 23699}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 62]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce927d5ffff`

## Record 378

R2 — 1394bus.sys. Addresses: `{"rva": 23725}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 63]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e921d5ffff`

## Record 379

R2 — 1394bus.sys. Addresses: `{"rva": 23739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 64]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce90fd5ffff`

## Record 380

R2 — 1394bus.sys. Addresses: `{"rva": 23765}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 65]`.

original_span: `0fc8894640`
fallback_hex: `9c86e0c1c01086e09d894640e909d5ffff`

## Record 381

R2 — 1394bus.sys. Addresses: `{"rva": 23779}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 66]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9f7d4ffff`

## Record 382

R2 — 1394bus.sys. Addresses: `{"rva": 23805}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 67]`.

original_span: `0fc8894634`
fallback_hex: `9c86e0c1c01086e09d894634e9f1d4ffff`

## Record 383

R2 — 1394bus.sys. Addresses: `{"rva": 23819}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 68]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9dfd4ffff`

## Record 384

R2 — 1394bus.sys. Addresses: `{"rva": 23845}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 69]`.

original_span: `0fc8894624`
fallback_hex: `9c86e0c1c01086e09d894624e9d9d4ffff`

## Record 385

R2 — 1394bus.sys. Addresses: `{"rva": 23859}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 70]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9c7d4ffff`

## Record 386

R2 — 1394bus.sys. Addresses: `{"rva": 23885}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 71]`.

original_span: `0fc88b7d08`
fallback_hex: `9c86e0c1c01086e09d8b7d08e9c1d4ffff`

## Record 387

R2 — 1394bus.sys. Addresses: `{"rva": 24063}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 72]`.

original_span: `0fc86857646d20`
fallback_hex: `9c86e0c1c01086e09d6857646d20e953d5ffff`

## Record 388

R2 — 1394bus.sys. Addresses: `{"rva": 25209}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 73]`.

original_span: `0fc833d28bc8`
fallback_hex: `9c86e0c1c01086e09d33d28bc8e9add9ffff`

## Record 389

R2 — 1394bus.sys. Addresses: `{"rva": 25532}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 74]`.

original_span: `0fc833d289835c030000`
fallback_hex: `9c86e0c1c01086e09d33d289835c030000e9d0daffff`

## Record 390

R2 — 1394bus.sys. Addresses: `{"rva": 25653}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 75]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce929dbffff`

## Record 391

R2 — 1394bus.sys. Addresses: `{"rva": 25926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 76]`.

original_span: `0fc88b4de8`
fallback_hex: `9c86e0c1c01086e09d8b4de8e91adcffff`

## Record 392

R2 — 1394bus.sys. Addresses: `{"rva": 26063}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 77]`.

original_span: `0fc8898360030000`
fallback_hex: `9c86e0c1c01086e09d898360030000e983dcffff`

## Record 393

R2 — 1394bus.sys. Addresses: `{"rva": 26083}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 78]`.

original_span: `0fc88b750c`
fallback_hex: `9c86e0c1c01086e09d8b750ce977dcffff`

## Record 394

R2 — 1394bus.sys. Addresses: `{"rva": 26588}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 79]`.

original_span: `0fc8898360030000`
fallback_hex: `9c86e0c1c01086e09d898360030000e950deffff`

## Record 395

R2 — 1394bus.sys. Addresses: `{"rva": 26608}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 80]`.

original_span: `0fc8898364030000`
fallback_hex: `9c86e0c1c01086e09d898364030000e944deffff`

## Record 396

R2 — 1394bus.sys. Addresses: `{"rva": 26794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 81]`.

original_span: `0fc8837d0c1f`
fallback_hex: `9c86e0c1c01086e09d837d0c1fe9dedeffff`

## Record 397

R2 — 1394bus.sys. Addresses: `{"rva": 26834}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 82]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce9e6deffff`

## Record 398

R2 — 1394bus.sys. Addresses: `{"rva": 27161}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 83]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce90de0ffff`

## Record 399

R2 — 1394bus.sys. Addresses: `{"rva": 27201}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 84]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce915e0ffff`

## Record 400

R2 — 1394bus.sys. Addresses: `{"rva": 27348}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 85]`.

original_span: `0fc889018b4d0c`
fallback_hex: `9c86e0c1c01086e09d89018b4d0ce988e0ffff`

## Record 401

R2 — 1394bus.sys. Addresses: `{"rva": 27437}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 86]`.

original_span: `0fc889018b4d0c`
fallback_hex: `9c86e0c1c01086e09d89018b4d0ce9c1e0ffff`

## Record 402

R2 — 1394bus.sys. Addresses: `{"rva": 27552}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 87]`.

original_span: `0fc8894750`
fallback_hex: `9c86e0c1c01086e09d894750e914e1ffff`

## Record 403

R2 — 1394bus.sys. Addresses: `{"rva": 28043}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 88]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce9dfe2ffff`

## Record 404

R2 — 1394bus.sys. Addresses: `{"rva": 28122}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 89]`.

original_span: `0fc85689466c`
fallback_hex: `9c86e0c1c01086e09d5689466ce90ee3ffff`

## Record 405

R2 — 1394bus.sys. Addresses: `{"rva": 28648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 90]`.

original_span: `0fc88d9f60030000`
fallback_hex: `9c86e0c1c01086e09d8d9f60030000e9fce4ffff`

## Record 406

R2 — 1394bus.sys. Addresses: `{"rva": 28670}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 91]`.

original_span: `0fc8898764030000`
fallback_hex: `9c86e0c1c01086e09d898764030000e9f2e4ffff`

## Record 407

R2 — 1394bus.sys. Addresses: `{"rva": 29270}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 92]`.

original_span: `0fc88d8f60030000`
fallback_hex: `9c86e0c1c01086e09d8d8f60030000e92ae7ffff`

## Record 408

R2 — 1394bus.sys. Addresses: `{"rva": 29292}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 93]`.

original_span: `0fc8898764030000`
fallback_hex: `9c86e0c1c01086e09d898764030000e920e7ffff`

## Record 409

R2 — 1394bus.sys. Addresses: `{"rva": 29323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 94]`.

original_span: `0fc833d289875c030000`
fallback_hex: `9c86e0c1c01086e09d33d289875c030000e91fe7ffff`

## Record 410

R2 — 1394bus.sys. Addresses: `{"rva": 29496}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 95]`.

original_span: `0fc833d28b4d14`
fallback_hex: `9c86e0c1c01086e09d33d28b4d14e9ace7ffff`

## Record 411

R2 — 1394bus.sys. Addresses: `{"rva": 29718}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 96]`.

original_span: `0fc889018b4d0c`
fallback_hex: `9c86e0c1c01086e09d89018b4d0ce96ae8ffff`

## Record 412

R2 — 1394bus.sys. Addresses: `{"rva": 29734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 97]`.

original_span: `0fc88b3dd8340100`
fallback_hex: `9c86e0c1c01086e09d8b3dd8340100e95ae8ffff`

## Record 413

R2 — 1394bus.sys. Addresses: `{"rva": 30172}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 98]`.

original_span: `0fc88d8f5c030000`
fallback_hex: `9c86e0c1c01086e09d8d8f5c030000e9f0e9ffff`

## Record 414

R2 — 1394bus.sys. Addresses: `{"rva": 30288}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[1, "new_changes", 99]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce944eaffff`

## Record 415

R2 — aha894x.sys. Addresses: `{"entry_rva": 1484, "guard_rva": 36592, "native_rva": 36720, "fallback_rva": 33344, "resume_rva": 1489}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 0]`.

original_span: `0fc8c1e804`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff2ffff`
native_hex: `0fc8c1e804e95776ffff`

## Record 416

R2 — aha894x.sys. Addresses: `{"entry_rva": 2550, "guard_rva": 36736, "native_rva": 36864, "fallback_rva": 33376, "resume_rva": 2555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 1]`.

original_span: `0fc88b4e14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff2ffff`
native_hex: `0fc88b4e14e9f179ffff`

## Record 417

R2 — aha894x.sys. Addresses: `{"entry_rva": 7453, "guard_rva": 36880, "native_rva": 37008, "fallback_rva": 33408, "resume_rva": 7458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 2]`.

original_span: `0fc8c1e808`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff2ffff`
native_hex: `0fc8c1e808e9888cffff`

## Record 418

R2 — aha894x.sys. Addresses: `{"entry_rva": 7579, "guard_rva": 37024, "native_rva": 37152, "fallback_rva": 33440, "resume_rva": 7589}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 3]`.

original_span: `0fc889038b8618010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff1ffff`
native_hex: `0fc889038b8618010000e9768cffff`

## Record 419

R2 — aha894x.sys. Addresses: `{"entry_rva": 7595, "guard_rva": 37168, "native_rva": 37296, "fallback_rva": 33472, "resume_rva": 7600}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 4]`.

original_span: `0fc8894304`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff1ffff`
native_hex: `0fc8894304e9f68bffff`

## Record 420

R2 — aha894x.sys. Addresses: `{"entry_rva": 9639, "guard_rva": 37312, "native_rva": 37440, "fallback_rva": 33504, "resume_rva": 9644}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 5]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff0ffff`
native_hex: `0fc88b4b18e96293ffff`

## Record 421

R2 — aha894x.sys. Addresses: `{"entry_rva": 9658, "guard_rva": 37456, "native_rva": 37584, "fallback_rva": 33536, "resume_rva": 9663}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 6]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff0ffff`
native_hex: `0fc88b4b18e9e592ffff`

## Record 422

R2 — aha894x.sys. Addresses: `{"entry_rva": 9678, "guard_rva": 37600, "native_rva": 37728, "fallback_rva": 33568, "resume_rva": 9683}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 7]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfefffff`
native_hex: `0fc88b4b18e96992ffff`

## Record 423

R2 — aha894x.sys. Addresses: `{"entry_rva": 9698, "guard_rva": 37744, "native_rva": 37872, "fallback_rva": 33600, "resume_rva": 9703}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 8]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fefffff`
native_hex: `0fc88b4b18e9ed91ffff`

## Record 424

R2 — aha894x.sys. Addresses: `{"entry_rva": 10283, "guard_rva": 37888, "native_rva": 38016, "fallback_rva": 33632, "resume_rva": 10288}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 9]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffeeffff`
native_hex: `0fc88b4b18e9a693ffff`

## Record 425

R2 — aha894x.sys. Addresses: `{"entry_rva": 10302, "guard_rva": 38032, "native_rva": 38160, "fallback_rva": 33664, "resume_rva": 10307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 10]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98feeffff`
native_hex: `0fc88b4b18e92993ffff`

## Record 426

R2 — aha894x.sys. Addresses: `{"entry_rva": 10322, "guard_rva": 38176, "native_rva": 38304, "fallback_rva": 33696, "resume_rva": 10327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 11]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91feeffff`
native_hex: `0fc88b4b18e9ad92ffff`

## Record 427

R2 — aha894x.sys. Addresses: `{"entry_rva": 10901, "guard_rva": 38320, "native_rva": 38448, "fallback_rva": 33728, "resume_rva": 10906}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 12]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afedffff`
native_hex: `0fc88b5318e96094ffff`

## Record 428

R2 — aha894x.sys. Addresses: `{"entry_rva": 10920, "guard_rva": 38464, "native_rva": 38592, "fallback_rva": 33760, "resume_rva": 10925}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 13]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fedffff`
native_hex: `0fc88b5318e9e393ffff`

## Record 429

R2 — aha894x.sys. Addresses: `{"entry_rva": 10940, "guard_rva": 38608, "native_rva": 38736, "fallback_rva": 33792, "resume_rva": 10945}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 14]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfecffff`
native_hex: `0fc88b5318e96793ffff`

## Record 430

R2 — aha894x.sys. Addresses: `{"entry_rva": 10960, "guard_rva": 38752, "native_rva": 38880, "fallback_rva": 33824, "resume_rva": 10965}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 15]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fecffff`
native_hex: `0fc88b5318e9eb92ffff`

## Record 431

R2 — aha894x.sys. Addresses: `{"entry_rva": 12130, "guard_rva": 38896, "native_rva": 39024, "fallback_rva": 33856, "resume_rva": 12135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 16]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efebffff`
native_hex: `0fc88b4b18e9ed96ffff`

## Record 432

R2 — aha894x.sys. Addresses: `{"entry_rva": 12149, "guard_rva": 39040, "native_rva": 39168, "fallback_rva": 33888, "resume_rva": 12154}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 17]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97febffff`
native_hex: `0fc88b4b18e97096ffff`

## Record 433

R2 — aha894x.sys. Addresses: `{"entry_rva": 12169, "guard_rva": 39184, "native_rva": 39312, "fallback_rva": 33920, "resume_rva": 12174}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 18]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90febffff`
native_hex: `0fc88b4b18e9f495ffff`

## Record 434

R2 — aha894x.sys. Addresses: `{"entry_rva": 12189, "guard_rva": 39328, "native_rva": 39456, "fallback_rva": 33952, "resume_rva": 12194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 19]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99feaffff`
native_hex: `0fc88b4b18e97895ffff`

## Record 435

R2 — aha894x.sys. Addresses: `{"entry_rva": 12687, "guard_rva": 39472, "native_rva": 39600, "fallback_rva": 33984, "resume_rva": 12692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 20]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92feaffff`
native_hex: `0fc88b4b18e9da96ffff`

## Record 436

R2 — aha894x.sys. Addresses: `{"entry_rva": 12706, "guard_rva": 39616, "native_rva": 39744, "fallback_rva": 34016, "resume_rva": 12711}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 21]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe9ffff`
native_hex: `0fc88b4b18e95d96ffff`

## Record 437

R2 — aha894x.sys. Addresses: `{"entry_rva": 12726, "guard_rva": 39760, "native_rva": 39888, "fallback_rva": 34048, "resume_rva": 12731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 22]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe9ffff`
native_hex: `0fc88b4b18e9e195ffff`

## Record 438

R2 — aha894x.sys. Addresses: `{"entry_rva": 12746, "guard_rva": 39904, "native_rva": 40032, "fallback_rva": 34080, "resume_rva": 12751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 23]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe8ffff`
native_hex: `0fc88b4b18e96595ffff`

## Record 439

R2 — aha894x.sys. Addresses: `{"entry_rva": 13699, "guard_rva": 40048, "native_rva": 40176, "fallback_rva": 34112, "resume_rva": 13704}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 24]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe8ffff`
native_hex: `0fc88b4b18e98e98ffff`

## Record 440

R2 — aha894x.sys. Addresses: `{"entry_rva": 22091, "guard_rva": 40192, "native_rva": 40320, "fallback_rva": 34144, "resume_rva": 22099}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 25]`.

original_span: `0fc88b8efc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe7ffff`
native_hex: `0fc88b8efc000000e9c6b8ffff`

## Record 441

R2 — aha894x.sys. Addresses: `{"entry_rva": 23458, "guard_rva": 40336, "native_rva": 40464, "fallback_rva": 34176, "resume_rva": 23463}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 26]`.

original_span: `0fc8c1e80a`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe7ffff`
native_hex: `0fc8c1e80ae98dbdffff`

## Record 442

R2 — aha894x.sys. Addresses: `{"entry_rva": 23476, "guard_rva": 40480, "native_rva": 40608, "fallback_rva": 34208, "resume_rva": 23481}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 27]`.

original_span: `0fc88b5508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe7ffff`
native_hex: `0fc88b5508e90fbdffff`

## Record 443

R2 — aha894x.sys. Addresses: `{"entry_rva": 23668, "guard_rva": 40624, "native_rva": 40752, "fallback_rva": 34240, "resume_rva": 23673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 28]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe6ffff`
native_hex: `0fc8c1e80ce93fbdffff`

## Record 444

R2 — aha894x.sys. Addresses: `{"entry_rva": 23725, "guard_rva": 40768, "native_rva": 40896, "fallback_rva": 34272, "resume_rva": 23730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 29]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe6ffff`
native_hex: `0fc8c1e80ce9e8bcffff`

## Record 445

R2 — aha894x.sys. Addresses: `{"entry_rva": 23806, "guard_rva": 40912, "native_rva": 41040, "fallback_rva": 34304, "resume_rva": 23811}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 30]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe5ffff`
native_hex: `0fc8c1e80ce9a9bcffff`

## Record 446

R2 — aha894x.sys. Addresses: `{"entry_rva": 23839, "guard_rva": 41056, "native_rva": 41184, "fallback_rva": 34336, "resume_rva": 23844}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 31]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe5ffff`
native_hex: `0fc8c1e80ce93abcffff`

## Record 447

R2 — aha894x.sys. Addresses: `{"entry_rva": 24037, "guard_rva": 41200, "native_rva": 41328, "fallback_rva": 34368, "resume_rva": 24042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 32]`.

original_span: `0fc8c1e80a`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe4ffff`
native_hex: `0fc8c1e80ae970bcffff`

## Record 448

R2 — aha894x.sys. Addresses: `{"entry_rva": 24056, "guard_rva": 41344, "native_rva": 41472, "fallback_rva": 34400, "resume_rva": 24061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 33]`.

original_span: `0fc8c1e804`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe4ffff`
native_hex: `0fc8c1e804e9f3bbffff`

## Record 449

R2 — aha894x.sys. Addresses: `{"entry_rva": 24097, "guard_rva": 41488, "native_rva": 41616, "fallback_rva": 34432, "resume_rva": 24102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 34]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe4ffff`
native_hex: `0fc8c1e810e98cbbffff`

## Record 450

R2 — aha894x.sys. Addresses: `{"entry_rva": 24144, "guard_rva": 41632, "native_rva": 41760, "fallback_rva": 34464, "resume_rva": 24149}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 35]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe3ffff`
native_hex: `0fc8c1e810e92bbbffff`

## Record 451

R2 — aha894x.sys. Addresses: `{"entry_rva": 24492, "guard_rva": 41776, "native_rva": 41904, "fallback_rva": 34496, "resume_rva": 24497}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 36]`.

original_span: `0fc88945c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe3ffff`
native_hex: `0fc88945c4e9f7bbffff`

## Record 452

R2 — aha894x.sys. Addresses: `{"entry_rva": 24506, "guard_rva": 41920, "native_rva": 42048, "fallback_rva": 34528, "resume_rva": 24511}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 37]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe2ffff`
native_hex: `0fc88945c8e975bbffff`

## Record 453

R2 — aha894x.sys. Addresses: `{"entry_rva": 24520, "guard_rva": 42064, "native_rva": 42192, "fallback_rva": 34560, "resume_rva": 24525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 38]`.

original_span: `0fc88945cc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe2ffff`
native_hex: `0fc88945cce9f3baffff`

## Record 454

R2 — aha894x.sys. Addresses: `{"entry_rva": 24534, "guard_rva": 42208, "native_rva": 42336, "fallback_rva": 34592, "resume_rva": 24541}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 39]`.

original_span: `0fc88bd08b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe1ffff`
native_hex: `0fc88bd08b4710e971baffff`

## Record 455

R2 — aha894x.sys. Addresses: `{"entry_rva": 24550, "guard_rva": 42352, "native_rva": 42480, "fallback_rva": 34624, "resume_rva": 24555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 40]`.

original_span: `0fc88945d4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe1ffff`
native_hex: `0fc88945d4e9f1b9ffff`

## Record 456

R2 — aha894x.sys. Addresses: `{"entry_rva": 24564, "guard_rva": 42496, "native_rva": 42624, "fallback_rva": 34656, "resume_rva": 24569}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 41]`.

original_span: `0fc88945d8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe0ffff`
native_hex: `0fc88945d8e96fb9ffff`

## Record 457

R2 — aha894x.sys. Addresses: `{"entry_rva": 24578, "guard_rva": 42640, "native_rva": 42768, "fallback_rva": 34688, "resume_rva": 24583}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 42]`.

original_span: `0fc88945dc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe0ffff`
native_hex: `0fc88945dce9edb8ffff`

## Record 458

R2 — aha894x.sys. Addresses: `{"entry_rva": 24592, "guard_rva": 42784, "native_rva": 42912, "fallback_rva": 34720, "resume_rva": 24597}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 43]`.

original_span: `0fc88945e0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe0ffff`
native_hex: `0fc88945e0e96bb8ffff`

## Record 459

R2 — aha894x.sys. Addresses: `{"entry_rva": 24606, "guard_rva": 42928, "native_rva": 43056, "fallback_rva": 34752, "resume_rva": 24611}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 44]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdfffff`
native_hex: `0fc88b7b18e9e9b7ffff`

## Record 460

R2 — aha894x.sys. Addresses: `{"entry_rva": 24809, "guard_rva": 43072, "native_rva": 43200, "fallback_rva": 34784, "resume_rva": 24814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 45]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdfffff`
native_hex: `0fc88b4b18e924b8ffff`

## Record 461

R2 — aha894x.sys. Addresses: `{"entry_rva": 24828, "guard_rva": 43216, "native_rva": 43344, "fallback_rva": 34816, "resume_rva": 24833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 46]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdeffff`
native_hex: `0fc88b4b18e9a7b7ffff`

## Record 462

R2 — aha894x.sys. Addresses: `{"entry_rva": 24848, "guard_rva": 43360, "native_rva": 43488, "fallback_rva": 34848, "resume_rva": 24853}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 47]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdeffff`
native_hex: `0fc88b4b18e92bb7ffff`

## Record 463

R2 — aha894x.sys. Addresses: `{"entry_rva": 24868, "guard_rva": 43504, "native_rva": 43632, "fallback_rva": 34880, "resume_rva": 24873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 48]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efddffff`
native_hex: `0fc88b4b18e9afb6ffff`

## Record 464

R2 — aha894x.sys. Addresses: `{"entry_rva": 25007, "guard_rva": 43648, "native_rva": 43776, "fallback_rva": 34912, "resume_rva": 25014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 49]`.

original_span: `0fc88bd08b4704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fddffff`
native_hex: `0fc88bd08b4704e9aab6ffff`

## Record 465

R2 — aha894x.sys. Addresses: `{"entry_rva": 25020, "guard_rva": 43792, "native_rva": 43920, "fallback_rva": 34944, "resume_rva": 25025}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 50]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fddffff`
native_hex: `0fc88945c8e927b6ffff`

## Record 466

R2 — aha894x.sys. Addresses: `{"entry_rva": 25034, "guard_rva": 43936, "native_rva": 44064, "fallback_rva": 34976, "resume_rva": 25039}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 51]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdcffff`
native_hex: `0fc88b470ce9a5b5ffff`

## Record 467

R2 — aha894x.sys. Addresses: `{"entry_rva": 25045, "guard_rva": 44080, "native_rva": 44208, "fallback_rva": 35008, "resume_rva": 25050}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 52]`.

original_span: `0fc88b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdcffff`
native_hex: `0fc88b4710e920b5ffff`

## Record 468

R2 — aha894x.sys. Addresses: `{"entry_rva": 25056, "guard_rva": 44224, "native_rva": 44352, "fallback_rva": 35040, "resume_rva": 25061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 53]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdbffff`
native_hex: `0fc88b7b18e99bb4ffff`

## Record 469

R2 — aha894x.sys. Addresses: `{"entry_rva": 25183, "guard_rva": 44368, "native_rva": 44496, "fallback_rva": 35072, "resume_rva": 25188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 54]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdbffff`
native_hex: `0fc88b5318e98ab4ffff`

## Record 470

R2 — aha894x.sys. Addresses: `{"entry_rva": 25202, "guard_rva": 44512, "native_rva": 44640, "fallback_rva": 35104, "resume_rva": 25207}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 55]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdaffff`
native_hex: `0fc88b5318e90db4ffff`

## Record 471

R2 — aha894x.sys. Addresses: `{"entry_rva": 25222, "guard_rva": 44656, "native_rva": 44784, "fallback_rva": 35136, "resume_rva": 25227}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 56]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdaffff`
native_hex: `0fc88b5318e991b3ffff`

## Record 472

R2 — aha894x.sys. Addresses: `{"entry_rva": 25242, "guard_rva": 44800, "native_rva": 44928, "fallback_rva": 35168, "resume_rva": 25247}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 57]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd9ffff`
native_hex: `0fc88b5318e915b3ffff`

## Record 473

R2 — aha894x.sys. Addresses: `{"entry_rva": 25876, "guard_rva": 44944, "native_rva": 45072, "fallback_rva": 35200, "resume_rva": 25881}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 58]`.

original_span: `0fc88945c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd9ffff`
native_hex: `0fc88945c4e9ffb4ffff`

## Record 474

R2 — aha894x.sys. Addresses: `{"entry_rva": 25890, "guard_rva": 45088, "native_rva": 45216, "fallback_rva": 35232, "resume_rva": 25895}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 59]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd9ffff`
native_hex: `0fc88945c8e97db4ffff`

## Record 475

R2 — aha894x.sys. Addresses: `{"entry_rva": 25904, "guard_rva": 45232, "native_rva": 45360, "fallback_rva": 35264, "resume_rva": 25909}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 60]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd8ffff`
native_hex: `0fc88b470ce9fbb3ffff`

## Record 476

R2 — aha894x.sys. Addresses: `{"entry_rva": 25915, "guard_rva": 45376, "native_rva": 45504, "fallback_rva": 35296, "resume_rva": 25920}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 61]`.

original_span: `0fc88945d0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd8ffff`
native_hex: `0fc88945d0e976b3ffff`

## Record 477

R2 — aha894x.sys. Addresses: `{"entry_rva": 25929, "guard_rva": 45520, "native_rva": 45648, "fallback_rva": 35328, "resume_rva": 25934}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 62]`.

original_span: `0fc88b45c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd7ffff`
native_hex: `0fc88b45c4e9f4b2ffff`

## Record 478

R2 — aha894x.sys. Addresses: `{"entry_rva": 26022, "guard_rva": 45664, "native_rva": 45792, "fallback_rva": 35360, "resume_rva": 26027}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 63]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd7ffff`
native_hex: `0fc88b4b18e9c1b2ffff`

## Record 479

R2 — aha894x.sys. Addresses: `{"entry_rva": 26041, "guard_rva": 45808, "native_rva": 45936, "fallback_rva": 35392, "resume_rva": 26046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 64]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd6ffff`
native_hex: `0fc88b4b18e944b2ffff`

## Record 480

R2 — aha894x.sys. Addresses: `{"entry_rva": 26061, "guard_rva": 45952, "native_rva": 46080, "fallback_rva": 35424, "resume_rva": 26066}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 65]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd6ffff`
native_hex: `0fc88b4b18e9c8b1ffff`

## Record 481

R2 — aha894x.sys. Addresses: `{"entry_rva": 26269, "guard_rva": 46096, "native_rva": 46224, "fallback_rva": 35456, "resume_rva": 26276}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 66]`.

original_span: `0fc88bd08b4704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd6ffff`
native_hex: `0fc88bd08b4704e908b2ffff`

## Record 482

R2 — aha894x.sys. Addresses: `{"entry_rva": 26282, "guard_rva": 46240, "native_rva": 46368, "fallback_rva": 35488, "resume_rva": 26287}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 67]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd5ffff`
native_hex: `0fc88945c8e985b1ffff`

## Record 483

R2 — aha894x.sys. Addresses: `{"entry_rva": 26296, "guard_rva": 46384, "native_rva": 46512, "fallback_rva": 35520, "resume_rva": 26301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 68]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd5ffff`
native_hex: `0fc88b470ce903b1ffff`

## Record 484

R2 — aha894x.sys. Addresses: `{"entry_rva": 26307, "guard_rva": 46528, "native_rva": 46656, "fallback_rva": 35552, "resume_rva": 26312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 69]`.

original_span: `0fc88b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd4ffff`
native_hex: `0fc88b4710e97eb0ffff`

## Record 485

R2 — aha894x.sys. Addresses: `{"entry_rva": 26318, "guard_rva": 46672, "native_rva": 46800, "fallback_rva": 35584, "resume_rva": 26323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 70]`.

original_span: `0fc88945d4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd4ffff`
native_hex: `0fc88945d4e9f9afffff`

## Record 486

R2 — aha894x.sys. Addresses: `{"entry_rva": 26394, "guard_rva": 46816, "native_rva": 46944, "fallback_rva": 35616, "resume_rva": 26399}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 71]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd3ffff`
native_hex: `0fc88b7b18e9b5afffff`

## Record 487

R2 — aha894x.sys. Addresses: `{"entry_rva": 26454, "guard_rva": 46960, "native_rva": 47088, "fallback_rva": 35648, "resume_rva": 26459}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 72]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd3ffff`
native_hex: `0fc88b4b18e961afffff`

## Record 488

R2 — aha894x.sys. Addresses: `{"entry_rva": 26473, "guard_rva": 47104, "native_rva": 47232, "fallback_rva": 35680, "resume_rva": 26478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 73]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd2ffff`
native_hex: `0fc88b4b18e9e4aeffff`

## Record 489

R2 — aha894x.sys. Addresses: `{"entry_rva": 28162, "guard_rva": 47248, "native_rva": 47376, "fallback_rva": 35712, "resume_rva": 28167}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "sites", 74]`.

original_span: `0fc85f5e5b`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd2ffff`
native_hex: `0fc85f5e5be9edb4ffff`

## Record 490

R2 — aha894x.sys. Addresses: `{"rva": 1484}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 0]`.

original_span: `0fc8c1e804`
fallback_hex: `9c86e0c1c01086e09dc1e804e98083ffff`

## Record 491

R2 — aha894x.sys. Addresses: `{"rva": 2550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 1]`.

original_span: `0fc88b4e14`
fallback_hex: `9c86e0c1c01086e09d8b4e14e98a87ffff`

## Record 492

R2 — aha894x.sys. Addresses: `{"rva": 7453}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 2]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e9919affff`

## Record 493

R2 — aha894x.sys. Addresses: `{"rva": 7579}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 3]`.

original_span: `0fc889038b8618010000`
fallback_hex: `9c86e0c1c01086e09d89038b8618010000e9ef9affff`

## Record 494

R2 — aha894x.sys. Addresses: `{"rva": 7595}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 4]`.

original_span: `0fc8894304`
fallback_hex: `9c86e0c1c01086e09d894304e9df9affff`

## Record 495

R2 — aha894x.sys. Addresses: `{"rva": 9639}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 5]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9bba2ffff`

## Record 496

R2 — aha894x.sys. Addresses: `{"rva": 9658}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 6]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9aea2ffff`

## Record 497

R2 — aha894x.sys. Addresses: `{"rva": 9678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 7]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9a2a2ffff`

## Record 498

R2 — aha894x.sys. Addresses: `{"rva": 9698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 8]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e996a2ffff`

## Record 499

R2 — aha894x.sys. Addresses: `{"rva": 10283}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 9]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9bfa4ffff`

## Record 500

R2 — aha894x.sys. Addresses: `{"rva": 10302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 10]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9b2a4ffff`

## Record 501

R2 — aha894x.sys. Addresses: `{"rva": 10322}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 11]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9a6a4ffff`

## Record 502

R2 — aha894x.sys. Addresses: `{"rva": 10901}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 12]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9c9a6ffff`

## Record 503

R2 — aha894x.sys. Addresses: `{"rva": 10920}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 13]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9bca6ffff`

## Record 504

R2 — aha894x.sys. Addresses: `{"rva": 10940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 14]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9b0a6ffff`

## Record 505

R2 — aha894x.sys. Addresses: `{"rva": 10960}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 15]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9a4a6ffff`

## Record 506

R2 — aha894x.sys. Addresses: `{"rva": 12130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 16]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e916abffff`

## Record 507

R2 — aha894x.sys. Addresses: `{"rva": 12149}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 17]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e909abffff`

## Record 508

R2 — aha894x.sys. Addresses: `{"rva": 12169}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 18]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fdaaffff`

## Record 509

R2 — aha894x.sys. Addresses: `{"rva": 12189}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 19]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9f1aaffff`

## Record 510

R2 — aha894x.sys. Addresses: `{"rva": 12687}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 20]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9c3acffff`

## Record 511

R2 — aha894x.sys. Addresses: `{"rva": 12706}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 21]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9b6acffff`

## Record 512

R2 — aha894x.sys. Addresses: `{"rva": 12726}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 22]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9aaacffff`

## Record 513

R2 — aha894x.sys. Addresses: `{"rva": 12746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 23]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e99eacffff`

## Record 514

R2 — aha894x.sys. Addresses: `{"rva": 13699}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 24]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e937b0ffff`

## Record 515

R2 — aha894x.sys. Addresses: `{"rva": 22091}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 25]`.

original_span: `0fc88b8efc000000`
fallback_hex: `9c86e0c1c01086e09d8b8efc000000e9dfd0ffff`

## Record 516

R2 — aha894x.sys. Addresses: `{"rva": 23458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 26]`.

original_span: `0fc8c1e80a`
fallback_hex: `9c86e0c1c01086e09dc1e80ae916d6ffff`

## Record 517

R2 — aha894x.sys. Addresses: `{"rva": 23476}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 27]`.

original_span: `0fc88b5508`
fallback_hex: `9c86e0c1c01086e09d8b5508e908d6ffff`

## Record 518

R2 — aha894x.sys. Addresses: `{"rva": 23668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 28]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9a8d6ffff`

## Record 519

R2 — aha894x.sys. Addresses: `{"rva": 23725}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 29]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9c1d6ffff`

## Record 520

R2 — aha894x.sys. Addresses: `{"rva": 23806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 30]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9f2d6ffff`

## Record 521

R2 — aha894x.sys. Addresses: `{"rva": 23839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 31]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9f3d6ffff`

## Record 522

R2 — aha894x.sys. Addresses: `{"rva": 24037}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 32]`.

original_span: `0fc8c1e80a`
fallback_hex: `9c86e0c1c01086e09dc1e80ae999d7ffff`

## Record 523

R2 — aha894x.sys. Addresses: `{"rva": 24056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 33]`.

original_span: `0fc8c1e804`
fallback_hex: `9c86e0c1c01086e09dc1e804e98cd7ffff`

## Record 524

R2 — aha894x.sys. Addresses: `{"rva": 24097}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 34]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e995d7ffff`

## Record 525

R2 — aha894x.sys. Addresses: `{"rva": 24144}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 35]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9a4d7ffff`

## Record 526

R2 — aha894x.sys. Addresses: `{"rva": 24492}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 36]`.

original_span: `0fc88945c4`
fallback_hex: `9c86e0c1c01086e09d8945c4e9e0d8ffff`

## Record 527

R2 — aha894x.sys. Addresses: `{"rva": 24506}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 37]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e9ced8ffff`

## Record 528

R2 — aha894x.sys. Addresses: `{"rva": 24520}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 38]`.

original_span: `0fc88945cc`
fallback_hex: `9c86e0c1c01086e09d8945cce9bcd8ffff`

## Record 529

R2 — aha894x.sys. Addresses: `{"rva": 24534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 39]`.

original_span: `0fc88bd08b4710`
fallback_hex: `9c86e0c1c01086e09d8bd08b4710e9aad8ffff`

## Record 530

R2 — aha894x.sys. Addresses: `{"rva": 24550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 40]`.

original_span: `0fc88945d4`
fallback_hex: `9c86e0c1c01086e09d8945d4e99ad8ffff`

## Record 531

R2 — aha894x.sys. Addresses: `{"rva": 24564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 41]`.

original_span: `0fc88945d8`
fallback_hex: `9c86e0c1c01086e09d8945d8e988d8ffff`

## Record 532

R2 — aha894x.sys. Addresses: `{"rva": 24578}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 42]`.

original_span: `0fc88945dc`
fallback_hex: `9c86e0c1c01086e09d8945dce976d8ffff`

## Record 533

R2 — aha894x.sys. Addresses: `{"rva": 24592}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 43]`.

original_span: `0fc88945e0`
fallback_hex: `9c86e0c1c01086e09d8945e0e964d8ffff`

## Record 534

R2 — aha894x.sys. Addresses: `{"rva": 24606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 44]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e952d8ffff`

## Record 535

R2 — aha894x.sys. Addresses: `{"rva": 24809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 45]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fdd8ffff`

## Record 536

R2 — aha894x.sys. Addresses: `{"rva": 24828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 46]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9f0d8ffff`

## Record 537

R2 — aha894x.sys. Addresses: `{"rva": 24848}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 47]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9e4d8ffff`

## Record 538

R2 — aha894x.sys. Addresses: `{"rva": 24868}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 48]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9d8d8ffff`

## Record 539

R2 — aha894x.sys. Addresses: `{"rva": 25007}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 49]`.

original_span: `0fc88bd08b4704`
fallback_hex: `9c86e0c1c01086e09d8bd08b4704e943d9ffff`

## Record 540

R2 — aha894x.sys. Addresses: `{"rva": 25020}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 50]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e930d9ffff`

## Record 541

R2 — aha894x.sys. Addresses: `{"rva": 25034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 51]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce91ed9ffff`

## Record 542

R2 — aha894x.sys. Addresses: `{"rva": 25045}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 52]`.

original_span: `0fc88b4710`
fallback_hex: `9c86e0c1c01086e09d8b4710e909d9ffff`

## Record 543

R2 — aha894x.sys. Addresses: `{"rva": 25056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 53]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e9f4d8ffff`

## Record 544

R2 — aha894x.sys. Addresses: `{"rva": 25183}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 54]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e953d9ffff`

## Record 545

R2 — aha894x.sys. Addresses: `{"rva": 25202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 55]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e946d9ffff`

## Record 546

R2 — aha894x.sys. Addresses: `{"rva": 25222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 56]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e93ad9ffff`

## Record 547

R2 — aha894x.sys. Addresses: `{"rva": 25242}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 57]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e92ed9ffff`

## Record 548

R2 — aha894x.sys. Addresses: `{"rva": 25876}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 58]`.

original_span: `0fc88945c4`
fallback_hex: `9c86e0c1c01086e09d8945c4e988dbffff`

## Record 549

R2 — aha894x.sys. Addresses: `{"rva": 25890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 59]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e976dbffff`

## Record 550

R2 — aha894x.sys. Addresses: `{"rva": 25904}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 60]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce964dbffff`

## Record 551

R2 — aha894x.sys. Addresses: `{"rva": 25915}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 61]`.

original_span: `0fc88945d0`
fallback_hex: `9c86e0c1c01086e09d8945d0e94fdbffff`

## Record 552

R2 — aha894x.sys. Addresses: `{"rva": 25929}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 62]`.

original_span: `0fc88b45c4`
fallback_hex: `9c86e0c1c01086e09d8b45c4e93ddbffff`

## Record 553

R2 — aha894x.sys. Addresses: `{"rva": 26022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 63]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e97adbffff`

## Record 554

R2 — aha894x.sys. Addresses: `{"rva": 26041}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 64]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e96ddbffff`

## Record 555

R2 — aha894x.sys. Addresses: `{"rva": 26061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 65]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e961dbffff`

## Record 556

R2 — aha894x.sys. Addresses: `{"rva": 26269}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 66]`.

original_span: `0fc88bd08b4704`
fallback_hex: `9c86e0c1c01086e09d8bd08b4704e911dcffff`

## Record 557

R2 — aha894x.sys. Addresses: `{"rva": 26282}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 67]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e9fedbffff`

## Record 558

R2 — aha894x.sys. Addresses: `{"rva": 26296}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 68]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce9ecdbffff`

## Record 559

R2 — aha894x.sys. Addresses: `{"rva": 26307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 69]`.

original_span: `0fc88b4710`
fallback_hex: `9c86e0c1c01086e09d8b4710e9d7dbffff`

## Record 560

R2 — aha894x.sys. Addresses: `{"rva": 26318}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 70]`.

original_span: `0fc88945d4`
fallback_hex: `9c86e0c1c01086e09d8945d4e9c2dbffff`

## Record 561

R2 — aha894x.sys. Addresses: `{"rva": 26394}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 71]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e9eedbffff`

## Record 562

R2 — aha894x.sys. Addresses: `{"rva": 26454}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 72]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e90adcffff`

## Record 563

R2 — aha894x.sys. Addresses: `{"rva": 26473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 73]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fddbffff`

## Record 564

R2 — aha894x.sys. Addresses: `{"rva": 28162}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[2, "new_changes", 74]`.

original_span: `0fc85f5e5b`
fallback_hex: `9c86e0c1c01086e09d5f5e5be976e2ffff`

## Record 565

R2 — ohci1394.sys. Addresses: `{"entry_rva": 10464, "guard_rva": 34256, "native_rva": 34384, "fallback_rva": 32912, "resume_rva": 10469}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 0]`.

original_span: `0fc8894648`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ffaffff`
native_hex: `0fc8894648e98ba2ffff`

## Record 566

R2 — ohci1394.sys. Addresses: `{"entry_rva": 10478, "guard_rva": 34400, "native_rva": 34528, "fallback_rva": 32944, "resume_rva": 10483}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 1]`.

original_span: `0fc889464c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff9ffff`
native_hex: `0fc889464ce909a2ffff`

## Record 567

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14336, "guard_rva": 34544, "native_rva": 34672, "fallback_rva": 32976, "resume_rva": 14343}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 2]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff9ffff`
native_hex: `0fc889018b4104e98bb0ffff`

## Record 568

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14425, "guard_rva": 34688, "native_rva": 34816, "fallback_rva": 33008, "resume_rva": 14432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 3]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff9ffff`
native_hex: `0fc889018b4104e954b0ffff`

## Record 569

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14713, "guard_rva": 34832, "native_rva": 34960, "fallback_rva": 33040, "resume_rva": 14720}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 4]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff8ffff`
native_hex: `0fc889018b4104e9e4b0ffff`

## Record 570

R2 — ohci1394.sys. Addresses: `{"entry_rva": 15801, "guard_rva": 34976, "native_rva": 35104, "fallback_rva": 33072, "resume_rva": 15809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 5]`.

original_span: `0fc88b3dec660100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff8ffff`
native_hex: `0fc88b3dec660100e994b4ffff`

## Record 571

R2 — ohci1394.sys. Addresses: `{"entry_rva": 15881, "guard_rva": 35120, "native_rva": 35248, "fallback_rva": 33104, "resume_rva": 15890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 6]`.

original_span: `0fc80bc1250fa000f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff7ffff`
native_hex: `0fc80bc1250fa000f0e954b4ffff`

## Record 572

R2 — ohci1394.sys. Addresses: `{"entry_rva": 15913, "guard_rva": 35264, "native_rva": 35392, "fallback_rva": 33136, "resume_rva": 15918}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 7]`.

original_span: `0fc880e4a0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff7ffff`
native_hex: `0fc880e4a0e9e4b3ffff`

## Record 573

R2 — ohci1394.sys. Addresses: `{"entry_rva": 24528, "guard_rva": 35408, "native_rva": 35536, "fallback_rva": 33168, "resume_rva": 24535}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 8]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dff6ffff`
native_hex: `0fc889068b4604e9fbd4ffff`

## Record 574

R2 — ohci1394.sys. Addresses: `{"entry_rva": 24541, "guard_rva": 35552, "native_rva": 35680, "fallback_rva": 33200, "resume_rva": 24546}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 9]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96ff6ffff`
native_hex: `0fc8894604e978d4ffff`

## Record 575

R2 — ohci1394.sys. Addresses: `{"entry_rva": 24860, "guard_rva": 35696, "native_rva": 35824, "fallback_rva": 33232, "resume_rva": 24867}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 10]`.

original_span: `0fc889068945d8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fff5ffff`
native_hex: `0fc889068945d8e927d5ffff`

## Record 576

R2 — ohci1394.sys. Addresses: `{"entry_rva": 24891, "guard_rva": 35840, "native_rva": 35968, "fallback_rva": 33264, "resume_rva": 24898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 11]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ff5ffff`
native_hex: `0fc889068b4604e9b6d4ffff`

## Record 577

R2 — ohci1394.sys. Addresses: `{"entry_rva": 24999, "guard_rva": 35984, "native_rva": 36112, "fallback_rva": 33296, "resume_rva": 25006}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 12]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ff5ffff`
native_hex: `0fc889068b4604e992d4ffff`

## Record 578

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25012, "guard_rva": 36128, "native_rva": 36256, "fallback_rva": 33328, "resume_rva": 25017}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 13]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff4ffff`
native_hex: `0fc8894604e90fd4ffff`

## Record 579

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25056, "guard_rva": 36272, "native_rva": 36400, "fallback_rva": 33360, "resume_rva": 25063}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 14]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff4ffff`
native_hex: `0fc889068b4604e9abd3ffff`

## Record 580

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25280, "guard_rva": 36416, "native_rva": 36544, "fallback_rva": 33392, "resume_rva": 25288}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 15]`.

original_span: `0fc88b8bc8120000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff3ffff`
native_hex: `0fc88b8bc8120000e9fbd3ffff`

## Record 581

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25306, "guard_rva": 36560, "native_rva": 36688, "fallback_rva": 33424, "resume_rva": 25314}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 16]`.

original_span: `0fc88b8bc8120000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff3ffff`
native_hex: `0fc88b8bc8120000e985d3ffff`

## Record 582

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25438, "guard_rva": 36704, "native_rva": 36832, "fallback_rva": 33456, "resume_rva": 25445}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 17]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff2ffff`
native_hex: `0fc889068b4604e979d3ffff`

## Record 583

R2 — ohci1394.sys. Addresses: `{"entry_rva": 25467, "guard_rva": 36848, "native_rva": 36976, "fallback_rva": 33488, "resume_rva": 25474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "sites", 18]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff2ffff`
native_hex: `0fc889068b4604e906d3ffff`

## Record 584

R2 — ohci1394.sys. Addresses: `{"rva": 10464}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 0]`.

original_span: `0fc8894648`
fallback_hex: `9c86e0c1c01086e09d894648e944a8ffff`

## Record 585

R2 — ohci1394.sys. Addresses: `{"rva": 10478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 1]`.

original_span: `0fc889464c`
fallback_hex: `9c86e0c1c01086e09d89464ce932a8ffff`

## Record 586

R2 — ohci1394.sys. Addresses: `{"rva": 14336}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 2]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e924b7ffff`

## Record 587

R2 — ohci1394.sys. Addresses: `{"rva": 14425}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 3]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e95db7ffff`

## Record 588

R2 — ohci1394.sys. Addresses: `{"rva": 14713}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 4]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e95db8ffff`

## Record 589

R2 — ohci1394.sys. Addresses: `{"rva": 15801}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 5]`.

original_span: `0fc88b3dec660100`
fallback_hex: `9c86e0c1c01086e09d8b3dec660100e97dbcffff`

## Record 590

R2 — ohci1394.sys. Addresses: `{"rva": 15881}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 6]`.

original_span: `0fc80bc1250fa000f0`
fallback_hex: `9c86e0c1c01086e09d0bc1250fa000f0e9adbcffff`

## Record 591

R2 — ohci1394.sys. Addresses: `{"rva": 15913}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 7]`.

original_span: `0fc880e4a0`
fallback_hex: `9c86e0c1c01086e09d80e4a0e9adbcffff`

## Record 592

R2 — ohci1394.sys. Addresses: `{"rva": 24528}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 8]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e934deffff`

## Record 593

R2 — ohci1394.sys. Addresses: `{"rva": 24541}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 9]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e921deffff`

## Record 594

R2 — ohci1394.sys. Addresses: `{"rva": 24860}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 10]`.

original_span: `0fc889068945d8`
fallback_hex: `9c86e0c1c01086e09d89068945d8e940dfffff`

## Record 595

R2 — ohci1394.sys. Addresses: `{"rva": 24891}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 11]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e93fdfffff`

## Record 596

R2 — ohci1394.sys. Addresses: `{"rva": 24999}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 12]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e98bdfffff`

## Record 597

R2 — ohci1394.sys. Addresses: `{"rva": 25012}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 13]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e978dfffff`

## Record 598

R2 — ohci1394.sys. Addresses: `{"rva": 25056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 14]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e984dfffff`

## Record 599

R2 — ohci1394.sys. Addresses: `{"rva": 25280}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 15]`.

original_span: `0fc88b8bc8120000`
fallback_hex: `9c86e0c1c01086e09d8b8bc8120000e944e0ffff`

## Record 600

R2 — ohci1394.sys. Addresses: `{"rva": 25306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 16]`.

original_span: `0fc88b8bc8120000`
fallback_hex: `9c86e0c1c01086e09d8b8bc8120000e93ee0ffff`

## Record 601

R2 — ohci1394.sys. Addresses: `{"rva": 25438}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 17]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9a2e0ffff`

## Record 602

R2 — ohci1394.sys. Addresses: `{"rva": 25467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[3, "new_changes", 18]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e99fe0ffff`

## Record 603

R2 — tilynx.sys. Addresses: `{"entry_rva": 1121, "guard_rva": 26096, "native_rva": 26224, "fallback_rva": 25168, "resume_rva": 1129}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 0]`.

original_span: `0fc88b8e28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fffbffff`
native_hex: `0fc88b8e28010000e9ec9dffff`

## Record 604

R2 — tilynx.sys. Addresses: `{"entry_rva": 1147, "guard_rva": 26240, "native_rva": 26368, "fallback_rva": 25200, "resume_rva": 1155}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 1]`.

original_span: `0fc88b8e28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ffbffff`
native_hex: `0fc88b8e28010000e9769dffff`

## Record 605

R2 — tilynx.sys. Addresses: `{"entry_rva": 3738, "guard_rva": 26384, "native_rva": 26512, "fallback_rva": 25232, "resume_rva": 3743}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 2]`.

original_span: `0fc88b4f18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ffbffff`
native_hex: `0fc88b4f18e905a7ffff`

## Record 606

R2 — tilynx.sys. Addresses: `{"entry_rva": 9467, "guard_rva": 26528, "native_rva": 26656, "fallback_rva": 25264, "resume_rva": 9474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 3]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9affaffff`
native_hex: `0fc889068b4604e9d6bcffff`

## Record 607

R2 — tilynx.sys. Addresses: `{"entry_rva": 9480, "guard_rva": 26672, "native_rva": 26800, "fallback_rva": 25296, "resume_rva": 9485}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 4]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ffaffff`
native_hex: `0fc8894604e953bcffff`

## Record 608

R2 — tilynx.sys. Addresses: `{"entry_rva": 9494, "guard_rva": 26816, "native_rva": 26944, "fallback_rva": 25328, "resume_rva": 9499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 5]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff9ffff`
native_hex: `0fc8894608e9d1bbffff`

## Record 609

R2 — tilynx.sys. Addresses: `{"entry_rva": 9562, "guard_rva": 26960, "native_rva": 27088, "fallback_rva": 25360, "resume_rva": 9567}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 6]`.

original_span: `0fc88b4df8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff9ffff`
native_hex: `0fc88b4df8e985bbffff`

## Record 610

R2 — tilynx.sys. Addresses: `{"entry_rva": 9739, "guard_rva": 27104, "native_rva": 27232, "fallback_rva": 25392, "resume_rva": 9744}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 7]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff8ffff`
native_hex: `0fc889460ce9a6bbffff`

## Record 611

R2 — tilynx.sys. Addresses: `{"entry_rva": 10310, "guard_rva": 27248, "native_rva": 27376, "fallback_rva": 25424, "resume_rva": 10315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 8]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff8ffff`
native_hex: `0fc889460ce951bdffff`

## Record 612

R2 — tilynx.sys. Addresses: `{"entry_rva": 21151, "guard_rva": 27392, "native_rva": 27520, "fallback_rva": 25456, "resume_rva": 21159}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "sites", 9]`.

original_span: `0fc8398644010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff8ffff`
native_hex: `0fc8398644010000e91ae7ffff`

## Record 613

R2 — tilynx.sys. Addresses: `{"rva": 1121}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 0]`.

original_span: `0fc88b8e28010000`
fallback_hex: `9c86e0c1c01086e09d8b8e28010000e905a2ffff`

## Record 614

R2 — tilynx.sys. Addresses: `{"rva": 1147}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 1]`.

original_span: `0fc88b8e28010000`
fallback_hex: `9c86e0c1c01086e09d8b8e28010000e9ffa1ffff`

## Record 615

R2 — tilynx.sys. Addresses: `{"rva": 3738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 2]`.

original_span: `0fc88b4f18`
fallback_hex: `9c86e0c1c01086e09d8b4f18e9feabffff`

## Record 616

R2 — tilynx.sys. Addresses: `{"rva": 9467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 3]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e93fc2ffff`

## Record 617

R2 — tilynx.sys. Addresses: `{"rva": 9480}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 4]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e92cc2ffff`

## Record 618

R2 — tilynx.sys. Addresses: `{"rva": 9494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 5]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e91ac2ffff`

## Record 619

R2 — tilynx.sys. Addresses: `{"rva": 9562}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 6]`.

original_span: `0fc88b4df8`
fallback_hex: `9c86e0c1c01086e09d8b4df8e93ec2ffff`

## Record 620

R2 — tilynx.sys. Addresses: `{"rva": 9739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 7]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce9cfc2ffff`

## Record 621

R2 — tilynx.sys. Addresses: `{"rva": 10310}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 8]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce9eac4ffff`

## Record 622

R2 — tilynx.sys. Addresses: `{"rva": 21151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[4, "new_changes", 9]`.

original_span: `0fc8398644010000`
fallback_hex: `9c86e0c1c01086e09d398644010000e923efffff`

## Record 623

R2 — pca200e.sys. Addresses: `{"entry_rva": 8712, "guard_rva": 32576, "native_rva": 32704, "fallback_rva": 31392, "resume_rva": 8720}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 0]`.

original_span: `0fc88986bc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fffaffff`
native_hex: `0fc88986bc000000e943a2ffff`

## Record 624

R2 — pca200e.sys. Addresses: `{"entry_rva": 8732, "guard_rva": 32720, "native_rva": 32848, "fallback_rva": 31424, "resume_rva": 8740}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 1]`.

original_span: `0fc88986c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ffaffff`
native_hex: `0fc88986c8000000e9c7a1ffff`

## Record 625

R2 — pca200e.sys. Addresses: `{"entry_rva": 8749, "guard_rva": 32864, "native_rva": 32992, "fallback_rva": 31456, "resume_rva": 8756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 2]`.

original_span: `0fc88bf88b413c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ffaffff`
native_hex: `0fc88bf88b413ce948a1ffff`

## Record 626

R2 — pca200e.sys. Addresses: `{"entry_rva": 8762, "guard_rva": 33008, "native_rva": 33136, "fallback_rva": 31488, "resume_rva": 8769}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 3]`.

original_span: `0fc88bd88b4140`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff9ffff`
native_hex: `0fc88bd88b4140e9c5a0ffff`

## Record 627

R2 — pca200e.sys. Addresses: `{"entry_rva": 8775, "guard_rva": 33152, "native_rva": 33280, "fallback_rva": 31520, "resume_rva": 8782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 4]`.

original_span: `0fc88bd08b4144`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff9ffff`
native_hex: `0fc88bd08b4144e942a0ffff`

## Record 628

R2 — pca200e.sys. Addresses: `{"entry_rva": 8788, "guard_rva": 33296, "native_rva": 33424, "fallback_rva": 31552, "resume_rva": 8794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 5]`.

original_span: `0fc803fb03f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff8ffff`
native_hex: `0fc803fb03f8e9bf9fffff`

## Record 629

R2 — pca200e.sys. Addresses: `{"entry_rva": 8814, "guard_rva": 33440, "native_rva": 33568, "fallback_rva": 31584, "resume_rva": 8819}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 6]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff8ffff`
native_hex: `0fc88945fce9499fffff`

## Record 630

R2 — pca200e.sys. Addresses: `{"entry_rva": 8831, "guard_rva": 33584, "native_rva": 33712, "fallback_rva": 31616, "resume_rva": 8841}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 7]`.

original_span: `0fc88bd08b81c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff7ffff`
native_hex: `0fc88bd08b81c8000000e9ca9effff`

## Record 631

R2 — pca200e.sys. Addresses: `{"entry_rva": 8847, "guard_rva": 33728, "native_rva": 33856, "fallback_rva": 31648, "resume_rva": 8857}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 8]`.

original_span: `0fc88bf88b81cc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff7ffff`
native_hex: `0fc88bf88b81cc000000e94a9effff`

## Record 632

R2 — pca200e.sys. Addresses: `{"entry_rva": 8863, "guard_rva": 33872, "native_rva": 34000, "fallback_rva": 31680, "resume_rva": 8873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 9]`.

original_span: `0fc88bd88b81d0000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff7ffff`
native_hex: `0fc88bd88b81d0000000e9ca9dffff`

## Record 633

R2 — pca200e.sys. Addresses: `{"entry_rva": 8879, "guard_rva": 34016, "native_rva": 34144, "fallback_rva": 31712, "resume_rva": 8887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "sites", 10]`.

original_span: `0fc88b8ed8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff6ffff`
native_hex: `0fc88b8ed8000000e94a9dffff`

## Record 634

R2 — pca200e.sys. Addresses: `{"rva": 8712}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 0]`.

original_span: `0fc88986bc000000`
fallback_hex: `9c86e0c1c01086e09d8986bc000000e95ca7ffff`

## Record 635

R2 — pca200e.sys. Addresses: `{"rva": 8732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 1]`.

original_span: `0fc88986c8000000`
fallback_hex: `9c86e0c1c01086e09d8986c8000000e950a7ffff`

## Record 636

R2 — pca200e.sys. Addresses: `{"rva": 8749}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 2]`.

original_span: `0fc88bf88b413c`
fallback_hex: `9c86e0c1c01086e09d8bf88b413ce941a7ffff`

## Record 637

R2 — pca200e.sys. Addresses: `{"rva": 8762}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 3]`.

original_span: `0fc88bd88b4140`
fallback_hex: `9c86e0c1c01086e09d8bd88b4140e92ea7ffff`

## Record 638

R2 — pca200e.sys. Addresses: `{"rva": 8775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 4]`.

original_span: `0fc88bd08b4144`
fallback_hex: `9c86e0c1c01086e09d8bd08b4144e91ba7ffff`

## Record 639

R2 — pca200e.sys. Addresses: `{"rva": 8788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 5]`.

original_span: `0fc803fb03f8`
fallback_hex: `9c86e0c1c01086e09d03fb03f8e908a7ffff`

## Record 640

R2 — pca200e.sys. Addresses: `{"rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 6]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce902a7ffff`

## Record 641

R2 — pca200e.sys. Addresses: `{"rva": 8831}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 7]`.

original_span: `0fc88bd08b81c8000000`
fallback_hex: `9c86e0c1c01086e09d8bd08b81c8000000e9f3a6ffff`

## Record 642

R2 — pca200e.sys. Addresses: `{"rva": 8847}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 8]`.

original_span: `0fc88bf88b81cc000000`
fallback_hex: `9c86e0c1c01086e09d8bf88b81cc000000e9e3a6ffff`

## Record 643

R2 — pca200e.sys. Addresses: `{"rva": 8863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 9]`.

original_span: `0fc88bd88b81d0000000`
fallback_hex: `9c86e0c1c01086e09d8bd88b81d0000000e9d3a6ffff`

## Record 644

R2 — pca200e.sys. Addresses: `{"rva": 8879}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[5, "new_changes", 10]`.

original_span: `0fc88b8ed8000000`
fallback_hex: `9c86e0c1c01086e09d8b8ed8000000e9c3a6ffff`

## Record 645

R2 — tm20dec.ax. Addresses: `{"entry_rva": 116113, "guard_rva": 1310720, "native_rva": 1310848, "fallback_rva": 1300992, "resume_rva": 116118}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "sites", 0]`.

original_span: `0fcb891c87`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd9ffff`
native_hex: `0fcb891c87e90cc5edff`

## Record 646

R2 — tm20dec.ax. Addresses: `{"entry_rva": 116140, "guard_rva": 1310864, "native_rva": 1310992, "fallback_rva": 1301024, "resume_rva": 116146}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "sites", 1]`.

original_span: `0fc80fcb0fc9`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd9ffff`
native_hex: `0fc80fcb0fc9e997c4edff`

## Record 647

R2 — tm20dec.ax. Addresses: `{"entry_rva": 116146, "guard_rva": 1311008, "native_rva": 1311136, "fallback_rva": 1301056, "resume_rva": 116151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "sites", 2]`.

original_span: `0fca894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd8ffff`
native_hex: `0fca894610e90dc4edff`

## Record 648

R2 — tm20dec.ax. Addresses: `{"rva": 116113}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "new_changes", 0]`.

original_span: `0fcb891c87`
fallback_hex: `9c86fbc1c31086fb9d891c87e985ebedff`

## Record 649

R2 — tm20dec.ax. Addresses: `{"rva": 116140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "new_changes", 1]`.

original_span: `0fc80fcb0fc9`
fallback_hex: `9c86e0c1c01086e09d9c86fbc1c31086fb9d9c86e9c1c11086e99de972ebedff`

## Record 650

R2 — tm20dec.ax. Addresses: `{"rva": 116146}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[6, "new_changes", 2]`.

original_span: `0fca894610`
fallback_hex: `9c86f2c1c21086f29d894610e966ebedff`

## Record 651

R2 — ddraw.dll. Addresses: `{"entry_rva": 193790, "guard_rva": 303104, "native_rva": 303232, "fallback_rva": 290816, "resume_rva": 193795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[7, "sites", 0]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcfffff`
native_hex: `0fca83c604e97954feff`

## Record 652

R2 — ddraw.dll. Addresses: `{"entry_rva": 193828, "guard_rva": 303248, "native_rva": 303376, "fallback_rva": 290848, "resume_rva": 193833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[7, "sites", 1]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fcfffff`
native_hex: `0fca83c604e90f54feff`

## Record 653

R2 — ddraw.dll. Addresses: `{"rva": 193790}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[7, "new_changes", 0]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e9f284feff`

## Record 654

R2 — ddraw.dll. Addresses: `{"rva": 193828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[7, "new_changes", 1]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e9f884feff`

## Record 655

R2 — qdv.dll. Addresses: `{"entry_rva": 60272, "guard_rva": 172032, "native_rva": 172160, "fallback_rva": 163840, "resume_rva": 60277}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "sites", 0]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdfffff`
native_hex: `0fc8c1e810e9eb4afeff`

## Record 656

R2 — qdv.dll. Addresses: `{"entry_rva": 60418, "guard_rva": 172176, "native_rva": 172304, "fallback_rva": 163872, "resume_rva": 60423}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "sites", 1]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdfffff`
native_hex: `0fc80f6ec8e9ed4afeff`

## Record 657

R2 — qdv.dll. Addresses: `{"entry_rva": 70076, "guard_rva": 172320, "native_rva": 172448, "fallback_rva": 163904, "resume_rva": 70081}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "sites", 2]`.

original_span: `0fcbc1eb10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdeffff`
native_hex: `0fcbc1eb10e91770feff`

## Record 658

R2 — qdv.dll. Addresses: `{"entry_rva": 71240, "guard_rva": 172464, "native_rva": 172592, "fallback_rva": 163936, "resume_rva": 71245}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "sites", 3]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdeffff`
native_hex: `0fc80f6ec8e91374feff`

## Record 659

R2 — qdv.dll. Addresses: `{"rva": 60272}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "new_changes", 0]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9646bfeff`

## Record 660

R2 — qdv.dll. Addresses: `{"rva": 60418}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "new_changes", 1]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9d66bfeff`

## Record 661

R2 — qdv.dll. Addresses: `{"rva": 70076}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "new_changes", 2]`.

original_span: `0fcbc1eb10`
fallback_hex: `9c86fbc1c31086fb9dc1eb10e97091feff`

## Record 662

R2 — qdv.dll. Addresses: `{"rva": 71240}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[8, "new_changes", 3]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9dc95feff`

## Record 663

R2 — qdvd.dll. Addresses: `{"entry_rva": 141193, "guard_rva": 286720, "native_rva": 286848, "fallback_rva": 278528, "resume_rva": 141198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "sites", 0]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdfffff`
native_hex: `0fc8894508e904c7fdff`

## Record 664

R2 — qdvd.dll. Addresses: `{"entry_rva": 179751, "guard_rva": 286864, "native_rva": 286992, "fallback_rva": 278560, "resume_rva": 179756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "sites", 1]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdfffff`
native_hex: `0fc8894508e9125dfeff`

## Record 665

R2 — qdvd.dll. Addresses: `{"entry_rva": 179770, "guard_rva": 287008, "native_rva": 287136, "fallback_rva": 278592, "resume_rva": 179775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "sites", 2]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdeffff`
native_hex: `0fc8c1e810e9955cfeff`

## Record 666

R2 — qdvd.dll. Addresses: `{"rva": 141193}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "new_changes", 0]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e97de7fdff`

## Record 667

R2 — qdvd.dll. Addresses: `{"rva": 179751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "new_changes", 1]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9fb7dfeff`

## Record 668

R2 — qdvd.dll. Addresses: `{"rva": 179770}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[9, "new_changes", 2]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9ee7dfeff`

## Record 669

R2 — quartz.dll. Addresses: `{"entry_rva": 370815, "guard_rva": 978944, "native_rva": 979072, "fallback_rva": 937984, "resume_rva": 370820}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 0]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99f5fffff`
native_hex: `0fc90f7e0fe9fab7f6ff`

## Record 670

R2 — quartz.dll. Addresses: `{"entry_rva": 370839, "guard_rva": 979088, "native_rva": 979216, "fallback_rva": 938016, "resume_rva": 370844}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 1]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92f5fffff`
native_hex: `0fca0f7e13e982b7f6ff`

## Record 671

R2 — quartz.dll. Addresses: `{"entry_rva": 370938, "guard_rva": 979232, "native_rva": 979360, "fallback_rva": 938048, "resume_rva": 370943}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 2]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bf5effff`
native_hex: `0fc90f7e0fe955b7f6ff`

## Record 672

R2 — quartz.dll. Addresses: `{"entry_rva": 370959, "guard_rva": 979376, "native_rva": 979504, "fallback_rva": 938080, "resume_rva": 370964}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 3]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94f5effff`
native_hex: `0fca0f7e13e9dab6f6ff`

## Record 673

R2 — quartz.dll. Addresses: `{"entry_rva": 371058, "guard_rva": 979520, "native_rva": 979648, "fallback_rva": 938112, "resume_rva": 371063}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 4]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9df5dffff`
native_hex: `0fc90f7e0fe9adb6f6ff`

## Record 674

R2 — quartz.dll. Addresses: `{"entry_rva": 371079, "guard_rva": 979664, "native_rva": 979792, "fallback_rva": 938144, "resume_rva": 371084}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 5]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96f5dffff`
native_hex: `0fca0f7e13e932b6f6ff`

## Record 675

R2 — quartz.dll. Addresses: `{"entry_rva": 371174, "guard_rva": 979808, "native_rva": 979936, "fallback_rva": 938176, "resume_rva": 371179}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 6]`.

original_span: `0fc90f7eea`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ff5cffff`
native_hex: `0fc90f7eeae901b6f6ff`

## Record 676

R2 — quartz.dll. Addresses: `{"entry_rva": 371182, "guard_rva": 979952, "native_rva": 980080, "fallback_rva": 938208, "resume_rva": 371187}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "sites", 7]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98f5cffff`
native_hex: `0fca0f7e13e979b5f6ff`

## Record 677

R2 — quartz.dll. Addresses: `{"rva": 370815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 0]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe97358f7ff`

## Record 678

R2 — quartz.dll. Addresses: `{"rva": 370839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 1]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e96b58f7ff`

## Record 679

R2 — quartz.dll. Addresses: `{"rva": 370938}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 2]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe9ae58f7ff`

## Record 680

R2 — quartz.dll. Addresses: `{"rva": 370959}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 3]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9a358f7ff`

## Record 681

R2 — quartz.dll. Addresses: `{"rva": 371058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 4]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe9e658f7ff`

## Record 682

R2 — quartz.dll. Addresses: `{"rva": 371079}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 5]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9db58f7ff`

## Record 683

R2 — quartz.dll. Addresses: `{"rva": 371174}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 6]`.

original_span: `0fc90f7eea`
fallback_hex: `9c86e9c1c11086e99d0f7eeae91a59f7ff`

## Record 684

R2 — quartz.dll. Addresses: `{"rva": 371182}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[10, "new_changes", 7]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e90259f7ff`

## Record 685

R2 — l3codeca.acm. Addresses: `{"entry_rva": 108950, "guard_rva": 624128, "native_rva": 624256, "fallback_rva": 612352, "resume_rva": 108957}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "sites", 0]`.

original_span: `0fca0fcb0fa5da`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd1ffff`
native_hex: `0fca0fcb0fa5dae91123f8ff`

## Record 686

R2 — l3codeca.acm. Addresses: `{"entry_rva": 120376, "guard_rva": 624272, "native_rva": 624400, "fallback_rva": 612384, "resume_rva": 120383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "sites", 1]`.

original_span: `0fca0fc80fa5c2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd1ffff`
native_hex: `0fca0fc80fa5c2e9234ff8ff`

## Record 687

R2 — l3codeca.acm. Addresses: `{"entry_rva": 120489, "guard_rva": 624416, "native_rva": 624544, "fallback_rva": 612416, "resume_rva": 120494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "sites", 2]`.

original_span: `0fc80fa5c2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd0ffff`
native_hex: `0fc80fa5c2e9044ff8ff`

## Record 688

R2 — l3codeca.acm. Addresses: `{"entry_rva": 120534, "guard_rva": 624560, "native_rva": 624688, "fallback_rva": 612448, "resume_rva": 120539}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "sites", 3]`.

original_span: `0fc80fa5c2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd0ffff`
native_hex: `0fc80fa5c2e9a14ef8ff`

## Record 689

R2 — l3codeca.acm. Addresses: `{"rva": 108950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "new_changes", 0]`.

original_span: `0fca0fcb0fa5da`
fallback_hex: `9c86f2c1c21086f29d9c86fbc1c31086fb9d0fa5dae98351f8ff`

## Record 690

R2 — l3codeca.acm. Addresses: `{"rva": 120376}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "new_changes", 1]`.

original_span: `0fca0fc80fa5c2`
fallback_hex: `9c86f2c1c21086f29d9c86e0c1c01086e09d0fa5c2e9057ef8ff`

## Record 691

R2 — l3codeca.acm. Addresses: `{"rva": 120489}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "new_changes", 2]`.

original_span: `0fc80fa5c2`
fallback_hex: `9c86e0c1c01086e09d0fa5c2e95d7ef8ff`

## Record 692

R2 — l3codeca.acm. Addresses: `{"rva": 120534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[11, "new_changes", 3]`.

original_span: `0fc80fa5c2`
fallback_hex: `9c86e0c1c01086e09d0fa5c2e96a7ef8ff`

## Record 693

R2 — wbemcomn.dll. Addresses: `{"entry_rva": 20244, "guard_rva": 548864, "native_rva": 548992, "fallback_rva": 536576, "resume_rva": 20250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[12, "sites", 0]`.

original_span: `f00fc10133c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcfffff`
native_hex: `f00fc10133c0e98feef7ff`

## Record 694

R2 — wbemcomn.dll. Addresses: `{"rva": 20244}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[12, "new_changes", 0]`.

original_span: `f00fc10133c0`
fallback_hex: `f0010133c0e9101ff8ff`

## Record 1941

R3 — not identified in this record. Addresses: `{"address": "0x438c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 0, "instructions", 0]`.

instruction: `mov ecx, dword ptr [esp + 4]`
bytes: `8b4c2404`

## Record 1942

R3 — not identified in this record. Addresses: `{"address": "0x4390"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 0, "instructions", 1]`.

instruction: `mov eax, dword ptr [esp + 8]`
bytes: `8b442408`

## Record 1943

R3 — not identified in this record. Addresses: `{"address": "0x4394"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 0, "instructions", 2]`.

instruction: `xchg dword ptr [ecx], eax`
bytes: `8701`

## Record 1944

R3 — not identified in this record. Addresses: `{"address": "0x4396"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 0, "instructions", 3]`.

instruction: `ret 8`
bytes: `c20800`

## Record 1953

R3 — neom.drv. Addresses: `{"entry_rva": 2462, "guard_rva": 9312, "native_rva": 9440, "fallback_rva": 9451, "resume_rva": 2468}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 0]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9a0e4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9b9e4ffff`

## Record 1954

R3 — neom.drv. Addresses: `{"entry_rva": 2494, "guard_rva": 9476, "native_rva": 9604, "fallback_rva": 9615, "resume_rva": 2500}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 1]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de91ce4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae935e4ffff`

## Record 1955

R3 — neom.drv. Addresses: `{"entry_rva": 2526, "guard_rva": 9640, "native_rva": 9768, "fallback_rva": 9779, "resume_rva": 2532}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 2]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de998e3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9b1e3ffff`

## Record 1956

R3 — neom.drv. Addresses: `{"entry_rva": 2558, "guard_rva": 9804, "native_rva": 9932, "fallback_rva": 9943, "resume_rva": 2564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 3]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de914e3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae92de3ffff`

## Record 1957

R3 — neom.drv. Addresses: `{"entry_rva": 2590, "guard_rva": 9968, "native_rva": 10096, "fallback_rva": 10107, "resume_rva": 2596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 4]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de990e2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9a9e2ffff`

## Record 1958

R3 — neom.drv. Addresses: `{"entry_rva": 2622, "guard_rva": 10132, "native_rva": 10260, "fallback_rva": 10271, "resume_rva": 2628}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 5]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de90ce2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae925e2ffff`

## Record 1959

R3 — neom.drv. Addresses: `{"entry_rva": 2654, "guard_rva": 10296, "native_rva": 10424, "fallback_rva": 10435, "resume_rva": 2660}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 6]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de988e1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9a1e1ffff`

## Record 1960

R3 — neom.drv. Addresses: `{"entry_rva": 2686, "guard_rva": 10460, "native_rva": 10588, "fallback_rva": 10599, "resume_rva": 2692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 7]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de904e1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae91de1ffff`

## Record 1961

R3 — neom.drv. Addresses: `{"entry_rva": 2718, "guard_rva": 10624, "native_rva": 10752, "fallback_rva": 10763, "resume_rva": 2724}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 8]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de980e0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae999e0ffff`

## Record 1962

R3 — neom.drv. Addresses: `{"entry_rva": 2750, "guard_rva": 10788, "native_rva": 10916, "fallback_rva": 10927, "resume_rva": 2756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 9]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9fcdfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae915e0ffff`

## Record 1963

R3 — neom.drv. Addresses: `{"entry_rva": 2782, "guard_rva": 10952, "native_rva": 11080, "fallback_rva": 11091, "resume_rva": 2788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 10]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de978dfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae991dfffff`

## Record 1964

R3 — neom.drv. Addresses: `{"entry_rva": 2814, "guard_rva": 11116, "native_rva": 11244, "fallback_rva": 11255, "resume_rva": 2820}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 11]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9f4deffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae90ddfffff`

## Record 1965

R3 — neom.drv. Addresses: `{"entry_rva": 2846, "guard_rva": 11280, "native_rva": 11408, "fallback_rva": 11419, "resume_rva": 2852}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 12]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de970deffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae989deffff`

## Record 1966

R3 — neom.drv. Addresses: `{"entry_rva": 2878, "guard_rva": 11444, "native_rva": 11572, "fallback_rva": 11583, "resume_rva": 2884}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 13]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9ecddffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae905deffff`

## Record 1967

R3 — neom.drv. Addresses: `{"entry_rva": 2910, "guard_rva": 11608, "native_rva": 11736, "fallback_rva": 11747, "resume_rva": 2916}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 14]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de968ddffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae981ddffff`

## Record 1968

R3 — neom.drv. Addresses: `{"entry_rva": 2942, "guard_rva": 11772, "native_rva": 11900, "fallback_rva": 11911, "resume_rva": 2948}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 15]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9e4dcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9fddcffff`

## Record 1969

R3 — neom.drv. Addresses: `{"entry_rva": 2980, "guard_rva": 11936, "native_rva": 12064, "fallback_rva": 12075, "resume_rva": 2986}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 16]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e96ddcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e97fdcffff`

## Record 1970

R3 — neom.drv. Addresses: `{"entry_rva": 2986, "guard_rva": 12096, "native_rva": 12224, "fallback_rva": 12235, "resume_rva": 2992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 17]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d3dbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e5dbffff`

## Record 1971

R3 — neom.drv. Addresses: `{"entry_rva": 3016, "guard_rva": 12256, "native_rva": 12384, "fallback_rva": 12395, "resume_rva": 3022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 18]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e951dbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e963dbffff`

## Record 1972

R3 — neom.drv. Addresses: `{"entry_rva": 3022, "guard_rva": 12416, "native_rva": 12544, "fallback_rva": 12555, "resume_rva": 3028}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 19]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b7daffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c9daffff`

## Record 1973

R3 — neom.drv. Addresses: `{"entry_rva": 3052, "guard_rva": 12576, "native_rva": 12704, "fallback_rva": 12715, "resume_rva": 3058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 20]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e935daffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e947daffff`

## Record 1974

R3 — neom.drv. Addresses: `{"entry_rva": 3058, "guard_rva": 12736, "native_rva": 12864, "fallback_rva": 12875, "resume_rva": 3064}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 21]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99bd9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9add9ffff`

## Record 1975

R3 — neom.drv. Addresses: `{"entry_rva": 3088, "guard_rva": 12896, "native_rva": 13024, "fallback_rva": 13035, "resume_rva": 3094}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 22]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e919d9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e92bd9ffff`

## Record 1976

R3 — neom.drv. Addresses: `{"entry_rva": 3094, "guard_rva": 13056, "native_rva": 13184, "fallback_rva": 13195, "resume_rva": 3100}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 23]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97fd8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e991d8ffff`

## Record 1977

R3 — neom.drv. Addresses: `{"entry_rva": 3124, "guard_rva": 13216, "native_rva": 13344, "fallback_rva": 13355, "resume_rva": 3130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 24]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9fdd7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e90fd8ffff`

## Record 1978

R3 — neom.drv. Addresses: `{"entry_rva": 3130, "guard_rva": 13376, "native_rva": 13504, "fallback_rva": 13515, "resume_rva": 3136}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 25]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e963d7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e975d7ffff`

## Record 1979

R3 — neom.drv. Addresses: `{"entry_rva": 3160, "guard_rva": 13536, "native_rva": 13664, "fallback_rva": 13675, "resume_rva": 3166}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 26]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9e1d6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9f3d6ffff`

## Record 1980

R3 — neom.drv. Addresses: `{"entry_rva": 3166, "guard_rva": 13696, "native_rva": 13824, "fallback_rva": 13835, "resume_rva": 3172}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 27]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e947d6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e959d6ffff`

## Record 1981

R3 — neom.drv. Addresses: `{"entry_rva": 3196, "guard_rva": 13856, "native_rva": 13984, "fallback_rva": 13995, "resume_rva": 3202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 28]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9c5d5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9d7d5ffff`

## Record 1982

R3 — neom.drv. Addresses: `{"entry_rva": 3202, "guard_rva": 14016, "native_rva": 14144, "fallback_rva": 14155, "resume_rva": 3208}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 29]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92bd5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93dd5ffff`

## Record 1983

R3 — neom.drv. Addresses: `{"entry_rva": 3232, "guard_rva": 14176, "native_rva": 14304, "fallback_rva": 14315, "resume_rva": 3238}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 30]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9a9d4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9bbd4ffff`

## Record 1984

R3 — neom.drv. Addresses: `{"entry_rva": 3238, "guard_rva": 14336, "native_rva": 14464, "fallback_rva": 14475, "resume_rva": 3244}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 31]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90fd4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e921d4ffff`

## Record 1985

R3 — neom.drv. Addresses: `{"entry_rva": 3268, "guard_rva": 14496, "native_rva": 14624, "fallback_rva": 14635, "resume_rva": 3274}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 32]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e98dd3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e99fd3ffff`

## Record 1986

R3 — neom.drv. Addresses: `{"entry_rva": 3274, "guard_rva": 14656, "native_rva": 14784, "fallback_rva": 14795, "resume_rva": 3280}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 33]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f3d2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e905d3ffff`

## Record 1987

R3 — neom.drv. Addresses: `{"entry_rva": 3304, "guard_rva": 14816, "native_rva": 14944, "fallback_rva": 14955, "resume_rva": 3310}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 34]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e971d2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e983d2ffff`

## Record 1988

R3 — neom.drv. Addresses: `{"entry_rva": 3310, "guard_rva": 14976, "native_rva": 15104, "fallback_rva": 15115, "resume_rva": 3316}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 35]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d7d1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e9d1ffff`

## Record 1989

R3 — neom.drv. Addresses: `{"entry_rva": 3340, "guard_rva": 15136, "native_rva": 15264, "fallback_rva": 15275, "resume_rva": 3346}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 36]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e955d1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e967d1ffff`

## Record 1990

R3 — neom.drv. Addresses: `{"entry_rva": 3346, "guard_rva": 15296, "native_rva": 15424, "fallback_rva": 15435, "resume_rva": 3352}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 37]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bbd0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cdd0ffff`

## Record 1991

R3 — neom.drv. Addresses: `{"entry_rva": 3376, "guard_rva": 15456, "native_rva": 15584, "fallback_rva": 15595, "resume_rva": 3382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 38]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e939d0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e94bd0ffff`

## Record 1992

R3 — neom.drv. Addresses: `{"entry_rva": 3382, "guard_rva": 15616, "native_rva": 15744, "fallback_rva": 15755, "resume_rva": 3388}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 39]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99fcfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b1cfffff`

## Record 1993

R3 — neom.drv. Addresses: `{"entry_rva": 3412, "guard_rva": 15776, "native_rva": 15904, "fallback_rva": 15915, "resume_rva": 3418}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 40]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e91dcfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e92fcfffff`

## Record 1994

R3 — neom.drv. Addresses: `{"entry_rva": 3418, "guard_rva": 15936, "native_rva": 16064, "fallback_rva": 16075, "resume_rva": 3424}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 41]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e983ceffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e995ceffff`

## Record 1995

R3 — neom.drv. Addresses: `{"entry_rva": 3448, "guard_rva": 16096, "native_rva": 16224, "fallback_rva": 16235, "resume_rva": 3454}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 42]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e901ceffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e913ceffff`

## Record 1996

R3 — neom.drv. Addresses: `{"entry_rva": 3454, "guard_rva": 16256, "native_rva": 16384, "fallback_rva": 16395, "resume_rva": 3460}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 43]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e967cdffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e979cdffff`

## Record 1997

R3 — neom.drv. Addresses: `{"entry_rva": 3484, "guard_rva": 16416, "native_rva": 16544, "fallback_rva": 16555, "resume_rva": 3490}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 44]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9e5ccffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9f7ccffff`

## Record 1998

R3 — neom.drv. Addresses: `{"entry_rva": 3490, "guard_rva": 16576, "native_rva": 16704, "fallback_rva": 16715, "resume_rva": 3496}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 45]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94bccffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95dccffff`

## Record 1999

R3 — neom.drv. Addresses: `{"entry_rva": 3520, "guard_rva": 16736, "native_rva": 16864, "fallback_rva": 16875, "resume_rva": 3526}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 46]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9c9cbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9dbcbffff`

## Record 2000

R3 — neom.drv. Addresses: `{"entry_rva": 3526, "guard_rva": 16896, "native_rva": 17024, "fallback_rva": 17035, "resume_rva": 3532}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 47]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92fcbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e941cbffff`

## Record 2001

R3 — neom.drv. Addresses: `{"entry_rva": 3561, "guard_rva": 17056, "native_rva": 17184, "fallback_rva": 17194, "resume_rva": 3566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 48]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9b3caffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9c4caffff`

## Record 2002

R3 — neom.drv. Addresses: `{"entry_rva": 3568, "guard_rva": 17212, "native_rva": 17340, "fallback_rva": 17351, "resume_rva": 3574}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 49]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91dcaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92fcaffff`

## Record 2003

R3 — neom.drv. Addresses: `{"entry_rva": 3597, "guard_rva": 17372, "native_rva": 17500, "fallback_rva": 17510, "resume_rva": 3602}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 50]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e99bc9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9acc9ffff`

## Record 2004

R3 — neom.drv. Addresses: `{"entry_rva": 3604, "guard_rva": 17528, "native_rva": 17656, "fallback_rva": 17667, "resume_rva": 3610}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 51]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e905c9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e917c9ffff`

## Record 2005

R3 — neom.drv. Addresses: `{"entry_rva": 3633, "guard_rva": 17688, "native_rva": 17816, "fallback_rva": 17826, "resume_rva": 3638}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 52]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e983c8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e994c8ffff`

## Record 2006

R3 — neom.drv. Addresses: `{"entry_rva": 3640, "guard_rva": 17844, "native_rva": 17972, "fallback_rva": 17983, "resume_rva": 3646}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 53]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9edc7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ffc7ffff`

## Record 2007

R3 — neom.drv. Addresses: `{"entry_rva": 3669, "guard_rva": 18004, "native_rva": 18132, "fallback_rva": 18142, "resume_rva": 3674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 54]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e96bc7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e97cc7ffff`

## Record 2008

R3 — neom.drv. Addresses: `{"entry_rva": 3676, "guard_rva": 18160, "native_rva": 18288, "fallback_rva": 18299, "resume_rva": 3682}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 55]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d5c6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e7c6ffff`

## Record 2009

R3 — neom.drv. Addresses: `{"entry_rva": 3705, "guard_rva": 18320, "native_rva": 18448, "fallback_rva": 18458, "resume_rva": 3710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 56]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e953c6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e964c6ffff`

## Record 2010

R3 — neom.drv. Addresses: `{"entry_rva": 3712, "guard_rva": 18476, "native_rva": 18604, "fallback_rva": 18615, "resume_rva": 3718}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 57]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bdc5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cfc5ffff`

## Record 2011

R3 — neom.drv. Addresses: `{"entry_rva": 3741, "guard_rva": 18636, "native_rva": 18764, "fallback_rva": 18774, "resume_rva": 3746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 58]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e93bc5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e94cc5ffff`

## Record 2012

R3 — neom.drv. Addresses: `{"entry_rva": 3748, "guard_rva": 18792, "native_rva": 18920, "fallback_rva": 18931, "resume_rva": 3754}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 59]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a5c4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b7c4ffff`

## Record 2013

R3 — neom.drv. Addresses: `{"entry_rva": 3777, "guard_rva": 18952, "native_rva": 19080, "fallback_rva": 19090, "resume_rva": 3782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 60]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e923c4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e934c4ffff`

## Record 2014

R3 — neom.drv. Addresses: `{"entry_rva": 3784, "guard_rva": 19108, "native_rva": 19236, "fallback_rva": 19247, "resume_rva": 3790}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 61]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98dc3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99fc3ffff`

## Record 2015

R3 — neom.drv. Addresses: `{"entry_rva": 3813, "guard_rva": 19268, "native_rva": 19396, "fallback_rva": 19406, "resume_rva": 3818}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 62]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e90bc3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e91cc3ffff`

## Record 2016

R3 — neom.drv. Addresses: `{"entry_rva": 3820, "guard_rva": 19424, "native_rva": 19552, "fallback_rva": 19563, "resume_rva": 3826}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 63]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e975c2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e987c2ffff`

## Record 2017

R3 — neom.drv. Addresses: `{"entry_rva": 3849, "guard_rva": 19584, "native_rva": 19712, "fallback_rva": 19722, "resume_rva": 3854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 64]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9f3c1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e904c2ffff`

## Record 2018

R3 — neom.drv. Addresses: `{"entry_rva": 3856, "guard_rva": 19740, "native_rva": 19868, "fallback_rva": 19879, "resume_rva": 3862}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 65]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95dc1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96fc1ffff`

## Record 2019

R3 — neom.drv. Addresses: `{"entry_rva": 3885, "guard_rva": 19900, "native_rva": 20028, "fallback_rva": 20038, "resume_rva": 3890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 66]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9dbc0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9ecc0ffff`

## Record 2020

R3 — neom.drv. Addresses: `{"entry_rva": 3892, "guard_rva": 20056, "native_rva": 20184, "fallback_rva": 20195, "resume_rva": 3898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 67]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e945c0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e957c0ffff`

## Record 2021

R3 — neom.drv. Addresses: `{"entry_rva": 3921, "guard_rva": 20216, "native_rva": 20344, "fallback_rva": 20354, "resume_rva": 3926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 68]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9c3bfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9d4bfffff`

## Record 2022

R3 — neom.drv. Addresses: `{"entry_rva": 3928, "guard_rva": 20372, "native_rva": 20500, "fallback_rva": 20511, "resume_rva": 3934}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 69]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92dbfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fbfffff`

## Record 2023

R3 — neom.drv. Addresses: `{"entry_rva": 3957, "guard_rva": 20532, "native_rva": 20660, "fallback_rva": 20670, "resume_rva": 3962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 70]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9abbeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9bcbeffff`

## Record 2024

R3 — neom.drv. Addresses: `{"entry_rva": 3964, "guard_rva": 20688, "native_rva": 20816, "fallback_rva": 20827, "resume_rva": 3970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 71]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915beffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927beffff`

## Record 2025

R3 — neom.drv. Addresses: `{"entry_rva": 3993, "guard_rva": 20848, "native_rva": 20976, "fallback_rva": 20986, "resume_rva": 3998}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 72]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e993bdffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9a4bdffff`

## Record 2026

R3 — neom.drv. Addresses: `{"entry_rva": 4000, "guard_rva": 21004, "native_rva": 21132, "fallback_rva": 21143, "resume_rva": 4006}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 73]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fdbcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fbdffff`

## Record 2027

R3 — neom.drv. Addresses: `{"entry_rva": 4029, "guard_rva": 21164, "native_rva": 21292, "fallback_rva": 21302, "resume_rva": 4034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 74]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e97bbcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e98cbcffff`

## Record 2028

R3 — neom.drv. Addresses: `{"entry_rva": 4036, "guard_rva": 21320, "native_rva": 21448, "fallback_rva": 21459, "resume_rva": 4042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 75]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5bbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7bbffff`

## Record 2029

R3 — neom.drv. Addresses: `{"entry_rva": 4065, "guard_rva": 21480, "native_rva": 21608, "fallback_rva": 21618, "resume_rva": 4070}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 76]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e963bbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e974bbffff`

## Record 2030

R3 — neom.drv. Addresses: `{"entry_rva": 4072, "guard_rva": 21636, "native_rva": 21764, "fallback_rva": 21775, "resume_rva": 4078}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 77]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cdbaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfbaffff`

## Record 2031

R3 — neom.drv. Addresses: `{"entry_rva": 4101, "guard_rva": 21796, "native_rva": 21924, "fallback_rva": 21934, "resume_rva": 4106}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 78]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e94bbaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e95cbaffff`

## Record 2032

R3 — neom.drv. Addresses: `{"entry_rva": 4108, "guard_rva": 21952, "native_rva": 22080, "fallback_rva": 22091, "resume_rva": 4114}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 79]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5b9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7b9ffff`

## Record 2033

R3 — neom.drv. Addresses: `{"entry_rva": 4145, "guard_rva": 22112, "native_rva": 22240, "fallback_rva": 22250, "resume_rva": 4150}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 80]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e93bb9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e94cb9ffff`

## Record 2034

R3 — neom.drv. Addresses: `{"entry_rva": 4152, "guard_rva": 22268, "native_rva": 22396, "fallback_rva": 22407, "resume_rva": 4158}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 81]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a5b8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b7b8ffff`

## Record 2035

R3 — neom.drv. Addresses: `{"entry_rva": 4181, "guard_rva": 22428, "native_rva": 22556, "fallback_rva": 22566, "resume_rva": 4186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 82]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e923b8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e934b8ffff`

## Record 2036

R3 — neom.drv. Addresses: `{"entry_rva": 4188, "guard_rva": 22584, "native_rva": 22712, "fallback_rva": 22723, "resume_rva": 4194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 83]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98db7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99fb7ffff`

## Record 2037

R3 — neom.drv. Addresses: `{"entry_rva": 4217, "guard_rva": 22744, "native_rva": 22872, "fallback_rva": 22882, "resume_rva": 4222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 84]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e90bb7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e91cb7ffff`

## Record 2038

R3 — neom.drv. Addresses: `{"entry_rva": 4224, "guard_rva": 22900, "native_rva": 23028, "fallback_rva": 23039, "resume_rva": 4230}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 85]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e975b6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e987b6ffff`

## Record 2039

R3 — neom.drv. Addresses: `{"entry_rva": 4253, "guard_rva": 23060, "native_rva": 23188, "fallback_rva": 23198, "resume_rva": 4258}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 86]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9f3b5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e904b6ffff`

## Record 2040

R3 — neom.drv. Addresses: `{"entry_rva": 4260, "guard_rva": 23216, "native_rva": 23344, "fallback_rva": 23355, "resume_rva": 4266}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 87]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95db5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96fb5ffff`

## Record 2041

R3 — neom.drv. Addresses: `{"entry_rva": 4289, "guard_rva": 23376, "native_rva": 23504, "fallback_rva": 23514, "resume_rva": 4294}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 88]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9dbb4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9ecb4ffff`

## Record 2042

R3 — neom.drv. Addresses: `{"entry_rva": 4296, "guard_rva": 23532, "native_rva": 23660, "fallback_rva": 23671, "resume_rva": 4302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 89]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e945b4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e957b4ffff`

## Record 2043

R3 — neom.drv. Addresses: `{"entry_rva": 4325, "guard_rva": 23692, "native_rva": 23820, "fallback_rva": 23830, "resume_rva": 4330}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 90]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9c3b3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9d4b3ffff`

## Record 2044

R3 — neom.drv. Addresses: `{"entry_rva": 4332, "guard_rva": 23848, "native_rva": 23976, "fallback_rva": 23987, "resume_rva": 4338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 91]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92db3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fb3ffff`

## Record 2045

R3 — neom.drv. Addresses: `{"entry_rva": 4361, "guard_rva": 24008, "native_rva": 24136, "fallback_rva": 24146, "resume_rva": 4366}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 92]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9abb2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9bcb2ffff`

## Record 2046

R3 — neom.drv. Addresses: `{"entry_rva": 4368, "guard_rva": 24164, "native_rva": 24292, "fallback_rva": 24303, "resume_rva": 4374}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 93]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915b2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927b2ffff`

## Record 2047

R3 — neom.drv. Addresses: `{"entry_rva": 4397, "guard_rva": 24324, "native_rva": 24452, "fallback_rva": 24462, "resume_rva": 4402}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 94]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e993b1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9a4b1ffff`

## Record 2048

R3 — neom.drv. Addresses: `{"entry_rva": 4404, "guard_rva": 24480, "native_rva": 24608, "fallback_rva": 24619, "resume_rva": 4410}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 95]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fdb0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fb1ffff`

## Record 2049

R3 — neom.drv. Addresses: `{"entry_rva": 4433, "guard_rva": 24640, "native_rva": 24768, "fallback_rva": 24778, "resume_rva": 4438}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 96]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e97bb0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e98cb0ffff`

## Record 2050

R3 — neom.drv. Addresses: `{"entry_rva": 4440, "guard_rva": 24796, "native_rva": 24924, "fallback_rva": 24935, "resume_rva": 4446}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 97]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5afffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7afffff`

## Record 2051

R3 — neom.drv. Addresses: `{"entry_rva": 4469, "guard_rva": 24956, "native_rva": 25084, "fallback_rva": 25094, "resume_rva": 4474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 98]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e963afffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e974afffff`

## Record 2052

R3 — neom.drv. Addresses: `{"entry_rva": 4476, "guard_rva": 25112, "native_rva": 25240, "fallback_rva": 25251, "resume_rva": 4482}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 99]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cdaeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfaeffff`

## Record 2053

R3 — neom.drv. Addresses: `{"entry_rva": 4505, "guard_rva": 25272, "native_rva": 25400, "fallback_rva": 25410, "resume_rva": 4510}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 100]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e94baeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e95caeffff`

## Record 2054

R3 — neom.drv. Addresses: `{"entry_rva": 4512, "guard_rva": 25428, "native_rva": 25556, "fallback_rva": 25567, "resume_rva": 4518}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 101]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5adffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7adffff`

## Record 2055

R3 — neom.drv. Addresses: `{"entry_rva": 4541, "guard_rva": 25588, "native_rva": 25716, "fallback_rva": 25726, "resume_rva": 4546}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 102]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e933adffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e944adffff`

## Record 2056

R3 — neom.drv. Addresses: `{"entry_rva": 4548, "guard_rva": 25744, "native_rva": 25872, "fallback_rva": 25883, "resume_rva": 4554}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 103]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99dacffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9afacffff`

## Record 2057

R3 — neom.drv. Addresses: `{"entry_rva": 4577, "guard_rva": 25904, "native_rva": 26032, "fallback_rva": 26042, "resume_rva": 4582}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 104]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e91bacffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e92cacffff`

## Record 2058

R3 — neom.drv. Addresses: `{"entry_rva": 4584, "guard_rva": 26060, "native_rva": 26188, "fallback_rva": 26199, "resume_rva": 4590}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 105]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e985abffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e997abffff`

## Record 2059

R3 — neom.drv. Addresses: `{"entry_rva": 4613, "guard_rva": 26220, "native_rva": 26348, "fallback_rva": 26358, "resume_rva": 4618}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 106]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e903abffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e914abffff`

## Record 2060

R3 — neom.drv. Addresses: `{"entry_rva": 4620, "guard_rva": 26376, "native_rva": 26504, "fallback_rva": 26515, "resume_rva": 4626}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 107]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96daaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97faaffff`

## Record 2061

R3 — neom.drv. Addresses: `{"entry_rva": 4649, "guard_rva": 26536, "native_rva": 26664, "fallback_rva": 26674, "resume_rva": 4654}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 108]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9eba9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9fca9ffff`

## Record 2062

R3 — neom.drv. Addresses: `{"entry_rva": 4656, "guard_rva": 26692, "native_rva": 26820, "fallback_rva": 26831, "resume_rva": 4662}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 109]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e955a9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e967a9ffff`

## Record 2063

R3 — neom.drv. Addresses: `{"entry_rva": 4685, "guard_rva": 26852, "native_rva": 26980, "fallback_rva": 26990, "resume_rva": 4690}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 110]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9d3a8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9e4a8ffff`

## Record 2064

R3 — neom.drv. Addresses: `{"entry_rva": 4692, "guard_rva": 27008, "native_rva": 27136, "fallback_rva": 27147, "resume_rva": 4698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 111]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93da8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94fa8ffff`

## Record 2065

R3 — neom.drv. Addresses: `{"entry_rva": 4729, "guard_rva": 27168, "native_rva": 27296, "fallback_rva": 27306, "resume_rva": 4734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 112]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9c3a7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9d4a7ffff`

## Record 2066

R3 — neom.drv. Addresses: `{"entry_rva": 4736, "guard_rva": 27324, "native_rva": 27452, "fallback_rva": 27463, "resume_rva": 4742}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 113]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92da7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fa7ffff`

## Record 2067

R3 — neom.drv. Addresses: `{"entry_rva": 4765, "guard_rva": 27484, "native_rva": 27612, "fallback_rva": 27622, "resume_rva": 4770}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 114]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9aba6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9bca6ffff`

## Record 2068

R3 — neom.drv. Addresses: `{"entry_rva": 4772, "guard_rva": 27640, "native_rva": 27768, "fallback_rva": 27779, "resume_rva": 4778}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 115]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915a6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927a6ffff`

## Record 2069

R3 — neom.drv. Addresses: `{"entry_rva": 4801, "guard_rva": 27800, "native_rva": 27928, "fallback_rva": 27938, "resume_rva": 4806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 116]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e993a5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9a4a5ffff`

## Record 2070

R3 — neom.drv. Addresses: `{"entry_rva": 4808, "guard_rva": 27956, "native_rva": 28084, "fallback_rva": 28095, "resume_rva": 4814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 117]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fda4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fa5ffff`

## Record 2071

R3 — neom.drv. Addresses: `{"entry_rva": 4837, "guard_rva": 28116, "native_rva": 28244, "fallback_rva": 28254, "resume_rva": 4842}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 118]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e97ba4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e98ca4ffff`

## Record 2072

R3 — neom.drv. Addresses: `{"entry_rva": 4844, "guard_rva": 28272, "native_rva": 28400, "fallback_rva": 28411, "resume_rva": 4850}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 119]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5a3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7a3ffff`

## Record 2073

R3 — neom.drv. Addresses: `{"entry_rva": 4873, "guard_rva": 28432, "native_rva": 28560, "fallback_rva": 28570, "resume_rva": 4878}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 120]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e963a3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e974a3ffff`

## Record 2074

R3 — neom.drv. Addresses: `{"entry_rva": 4880, "guard_rva": 28588, "native_rva": 28716, "fallback_rva": 28727, "resume_rva": 4886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 121]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cda2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfa2ffff`

## Record 2075

R3 — neom.drv. Addresses: `{"entry_rva": 4909, "guard_rva": 28748, "native_rva": 28876, "fallback_rva": 28886, "resume_rva": 4914}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 122]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e94ba2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e95ca2ffff`

## Record 2076

R3 — neom.drv. Addresses: `{"entry_rva": 4916, "guard_rva": 28904, "native_rva": 29032, "fallback_rva": 29043, "resume_rva": 4922}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 123]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5a1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7a1ffff`

## Record 2077

R3 — neom.drv. Addresses: `{"entry_rva": 4945, "guard_rva": 29064, "native_rva": 29192, "fallback_rva": 29202, "resume_rva": 4950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 124]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e933a1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e944a1ffff`

## Record 2078

R3 — neom.drv. Addresses: `{"entry_rva": 4952, "guard_rva": 29220, "native_rva": 29348, "fallback_rva": 29359, "resume_rva": 4958}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 125]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99da0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9afa0ffff`

## Record 2079

R3 — neom.drv. Addresses: `{"entry_rva": 4981, "guard_rva": 29380, "native_rva": 29508, "fallback_rva": 29518, "resume_rva": 4986}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 126]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e91ba0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e92ca0ffff`

## Record 2080

R3 — neom.drv. Addresses: `{"entry_rva": 4988, "guard_rva": 29536, "native_rva": 29664, "fallback_rva": 29675, "resume_rva": 4994}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 127]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9859fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9979fffff`

## Record 2081

R3 — neom.drv. Addresses: `{"entry_rva": 5017, "guard_rva": 29696, "native_rva": 29824, "fallback_rva": 29834, "resume_rva": 5022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 128]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9039fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9149fffff`

## Record 2082

R3 — neom.drv. Addresses: `{"entry_rva": 5024, "guard_rva": 29852, "native_rva": 29980, "fallback_rva": 29991, "resume_rva": 5030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 129]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96d9effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97f9effff`

## Record 2083

R3 — neom.drv. Addresses: `{"entry_rva": 5053, "guard_rva": 30012, "native_rva": 30140, "fallback_rva": 30150, "resume_rva": 5058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 130]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9eb9dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9fc9dffff`

## Record 2084

R3 — neom.drv. Addresses: `{"entry_rva": 5060, "guard_rva": 30168, "native_rva": 30296, "fallback_rva": 30307, "resume_rva": 5066}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 131]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9559dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9679dffff`

## Record 2085

R3 — neom.drv. Addresses: `{"entry_rva": 5089, "guard_rva": 30328, "native_rva": 30456, "fallback_rva": 30466, "resume_rva": 5094}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 132]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9d39cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9e49cffff`

## Record 2086

R3 — neom.drv. Addresses: `{"entry_rva": 5096, "guard_rva": 30484, "native_rva": 30612, "fallback_rva": 30623, "resume_rva": 5102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 133]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d9cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f9cffff`

## Record 2087

R3 — neom.drv. Addresses: `{"entry_rva": 5125, "guard_rva": 30644, "native_rva": 30772, "fallback_rva": 30782, "resume_rva": 5130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 134]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9bb9bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9cc9bffff`

## Record 2088

R3 — neom.drv. Addresses: `{"entry_rva": 5132, "guard_rva": 30800, "native_rva": 30928, "fallback_rva": 30939, "resume_rva": 5138}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 135]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9259bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9379bffff`

## Record 2089

R3 — neom.drv. Addresses: `{"entry_rva": 5161, "guard_rva": 30960, "native_rva": 31088, "fallback_rva": 31098, "resume_rva": 5166}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 136]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9a39affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9b49affff`

## Record 2090

R3 — neom.drv. Addresses: `{"entry_rva": 5168, "guard_rva": 31116, "native_rva": 31244, "fallback_rva": 31255, "resume_rva": 5174}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 137]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d9affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f9affff`

## Record 2091

R3 — neom.drv. Addresses: `{"entry_rva": 5197, "guard_rva": 31276, "native_rva": 31404, "fallback_rva": 31414, "resume_rva": 5202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 138]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e98b99ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e99c99ffff`

## Record 2092

R3 — neom.drv. Addresses: `{"entry_rva": 5204, "guard_rva": 31432, "native_rva": 31560, "fallback_rva": 31571, "resume_rva": 5210}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 139]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f598ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90799ffff`

## Record 2093

R3 — neom.drv. Addresses: `{"entry_rva": 5233, "guard_rva": 31592, "native_rva": 31720, "fallback_rva": 31730, "resume_rva": 5238}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 140]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e97398ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e98498ffff`

## Record 2094

R3 — neom.drv. Addresses: `{"entry_rva": 5240, "guard_rva": 31748, "native_rva": 31876, "fallback_rva": 31887, "resume_rva": 5246}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 141]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd97ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef97ffff`

## Record 2095

R3 — neom.drv. Addresses: `{"entry_rva": 5269, "guard_rva": 31908, "native_rva": 32036, "fallback_rva": 32046, "resume_rva": 5274}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 142]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e95b97ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e96c97ffff`

## Record 2096

R3 — neom.drv. Addresses: `{"entry_rva": 5276, "guard_rva": 32064, "native_rva": 32192, "fallback_rva": 32203, "resume_rva": 5282}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 143]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c596ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d796ffff`

## Record 2097

R3 — neom.drv. Addresses: `{"entry_rva": 5313, "guard_rva": 32224, "native_rva": 32352, "fallback_rva": 32362, "resume_rva": 5318}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 144]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e94b96ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e95c96ffff`

## Record 2098

R3 — neom.drv. Addresses: `{"entry_rva": 5320, "guard_rva": 32380, "native_rva": 32508, "fallback_rva": 32519, "resume_rva": 5326}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 145]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b595ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c795ffff`

## Record 2099

R3 — neom.drv. Addresses: `{"entry_rva": 5349, "guard_rva": 32540, "native_rva": 32668, "fallback_rva": 32678, "resume_rva": 5354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 146]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e93395ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e94495ffff`

## Record 2100

R3 — neom.drv. Addresses: `{"entry_rva": 5356, "guard_rva": 32696, "native_rva": 32824, "fallback_rva": 32835, "resume_rva": 5362}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 147]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99d94ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9af94ffff`

## Record 2101

R3 — neom.drv. Addresses: `{"entry_rva": 5385, "guard_rva": 32856, "native_rva": 32984, "fallback_rva": 32994, "resume_rva": 5390}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 148]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e91b94ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e92c94ffff`

## Record 2102

R3 — neom.drv. Addresses: `{"entry_rva": 5392, "guard_rva": 33012, "native_rva": 33140, "fallback_rva": 33151, "resume_rva": 5398}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 149]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98593ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99793ffff`

## Record 2103

R3 — neom.drv. Addresses: `{"entry_rva": 5421, "guard_rva": 33172, "native_rva": 33300, "fallback_rva": 33310, "resume_rva": 5426}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 150]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e90393ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e91493ffff`

## Record 2104

R3 — neom.drv. Addresses: `{"entry_rva": 5428, "guard_rva": 33328, "native_rva": 33456, "fallback_rva": 33467, "resume_rva": 5434}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 151]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96d92ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97f92ffff`

## Record 2105

R3 — neom.drv. Addresses: `{"entry_rva": 5457, "guard_rva": 33488, "native_rva": 33616, "fallback_rva": 33626, "resume_rva": 5462}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 152]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9eb91ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9fc91ffff`

## Record 2106

R3 — neom.drv. Addresses: `{"entry_rva": 5464, "guard_rva": 33644, "native_rva": 33772, "fallback_rva": 33783, "resume_rva": 5470}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 153]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95591ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96791ffff`

## Record 2107

R3 — neom.drv. Addresses: `{"entry_rva": 5493, "guard_rva": 33804, "native_rva": 33932, "fallback_rva": 33942, "resume_rva": 5498}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 154]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9d390ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9e490ffff`

## Record 2108

R3 — neom.drv. Addresses: `{"entry_rva": 5500, "guard_rva": 33960, "native_rva": 34088, "fallback_rva": 34099, "resume_rva": 5506}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 155]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d90ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f90ffff`

## Record 2109

R3 — neom.drv. Addresses: `{"entry_rva": 5529, "guard_rva": 34120, "native_rva": 34248, "fallback_rva": 34258, "resume_rva": 5534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 156]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9bb8fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9cc8fffff`

## Record 2110

R3 — neom.drv. Addresses: `{"entry_rva": 5536, "guard_rva": 34276, "native_rva": 34404, "fallback_rva": 34415, "resume_rva": 5542}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 157]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9258fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9378fffff`

## Record 2111

R3 — neom.drv. Addresses: `{"entry_rva": 5565, "guard_rva": 34436, "native_rva": 34564, "fallback_rva": 34574, "resume_rva": 5570}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 158]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9a38effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9b48effff`

## Record 2112

R3 — neom.drv. Addresses: `{"entry_rva": 5572, "guard_rva": 34592, "native_rva": 34720, "fallback_rva": 34731, "resume_rva": 5578}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 159]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d8effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f8effff`

## Record 2113

R3 — neom.drv. Addresses: `{"entry_rva": 5601, "guard_rva": 34752, "native_rva": 34880, "fallback_rva": 34890, "resume_rva": 5606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 160]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e98b8dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e99c8dffff`

## Record 2114

R3 — neom.drv. Addresses: `{"entry_rva": 5608, "guard_rva": 34908, "native_rva": 35036, "fallback_rva": 35047, "resume_rva": 5614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 161]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f58cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9078dffff`

## Record 2115

R3 — neom.drv. Addresses: `{"entry_rva": 5637, "guard_rva": 35068, "native_rva": 35196, "fallback_rva": 35206, "resume_rva": 5642}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 162]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9738cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9848cffff`

## Record 2116

R3 — neom.drv. Addresses: `{"entry_rva": 5644, "guard_rva": 35224, "native_rva": 35352, "fallback_rva": 35363, "resume_rva": 5650}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 163]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd8bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef8bffff`

## Record 2117

R3 — neom.drv. Addresses: `{"entry_rva": 5673, "guard_rva": 35384, "native_rva": 35512, "fallback_rva": 35522, "resume_rva": 5678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 164]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e95b8bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e96c8bffff`

## Record 2118

R3 — neom.drv. Addresses: `{"entry_rva": 5680, "guard_rva": 35540, "native_rva": 35668, "fallback_rva": 35679, "resume_rva": 5686}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 165]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c58affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d78affff`

## Record 2119

R3 — neom.drv. Addresses: `{"entry_rva": 5709, "guard_rva": 35700, "native_rva": 35828, "fallback_rva": 35838, "resume_rva": 5714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 166]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9438affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9548affff`

## Record 2120

R3 — neom.drv. Addresses: `{"entry_rva": 5716, "guard_rva": 35856, "native_rva": 35984, "fallback_rva": 35995, "resume_rva": 5722}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 167]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad89ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf89ffff`

## Record 2121

R3 — neom.drv. Addresses: `{"entry_rva": 5745, "guard_rva": 36016, "native_rva": 36144, "fallback_rva": 36154, "resume_rva": 5750}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 168]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e92b89ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e93c89ffff`

## Record 2122

R3 — neom.drv. Addresses: `{"entry_rva": 5752, "guard_rva": 36172, "native_rva": 36300, "fallback_rva": 36311, "resume_rva": 5758}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 169]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99588ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a788ffff`

## Record 2123

R3 — neom.drv. Addresses: `{"entry_rva": 5781, "guard_rva": 36332, "native_rva": 36460, "fallback_rva": 36470, "resume_rva": 5786}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 170]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e91388ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e92488ffff`

## Record 2124

R3 — neom.drv. Addresses: `{"entry_rva": 5788, "guard_rva": 36488, "native_rva": 36616, "fallback_rva": 36627, "resume_rva": 5794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 171]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d87ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f87ffff`

## Record 2125

R3 — neom.drv. Addresses: `{"entry_rva": 5817, "guard_rva": 36648, "native_rva": 36776, "fallback_rva": 36786, "resume_rva": 5822}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 172]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9fb86ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e90c87ffff`

## Record 2126

R3 — neom.drv. Addresses: `{"entry_rva": 5824, "guard_rva": 36804, "native_rva": 36932, "fallback_rva": 36943, "resume_rva": 5830}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 173]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96586ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97786ffff`

## Record 2127

R3 — neom.drv. Addresses: `{"entry_rva": 5853, "guard_rva": 36964, "native_rva": 37092, "fallback_rva": 37102, "resume_rva": 5858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 174]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9e385ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9f485ffff`

## Record 2128

R3 — neom.drv. Addresses: `{"entry_rva": 5860, "guard_rva": 37120, "native_rva": 37248, "fallback_rva": 37259, "resume_rva": 5866}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 175]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d85ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f85ffff`

## Record 2129

R3 — neom.drv. Addresses: `{"entry_rva": 5897, "guard_rva": 37280, "native_rva": 37408, "fallback_rva": 37418, "resume_rva": 5902}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 176]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9d384ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9e484ffff`

## Record 2130

R3 — neom.drv. Addresses: `{"entry_rva": 5904, "guard_rva": 37436, "native_rva": 37564, "fallback_rva": 37575, "resume_rva": 5910}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 177]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d84ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f84ffff`

## Record 2131

R3 — neom.drv. Addresses: `{"entry_rva": 5933, "guard_rva": 37596, "native_rva": 37724, "fallback_rva": 37734, "resume_rva": 5938}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 178]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9bb83ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9cc83ffff`

## Record 2132

R3 — neom.drv. Addresses: `{"entry_rva": 5940, "guard_rva": 37752, "native_rva": 37880, "fallback_rva": 37891, "resume_rva": 5946}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 179]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92583ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93783ffff`

## Record 2133

R3 — neom.drv. Addresses: `{"entry_rva": 5969, "guard_rva": 37912, "native_rva": 38040, "fallback_rva": 38050, "resume_rva": 5974}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 180]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9a382ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9b482ffff`

## Record 2134

R3 — neom.drv. Addresses: `{"entry_rva": 5976, "guard_rva": 38068, "native_rva": 38196, "fallback_rva": 38207, "resume_rva": 5982}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 181]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d82ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f82ffff`

## Record 2135

R3 — neom.drv. Addresses: `{"entry_rva": 6005, "guard_rva": 38228, "native_rva": 38356, "fallback_rva": 38366, "resume_rva": 6010}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 182]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e98b81ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e99c81ffff`

## Record 2136

R3 — neom.drv. Addresses: `{"entry_rva": 6012, "guard_rva": 38384, "native_rva": 38512, "fallback_rva": 38523, "resume_rva": 6018}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 183]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f580ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90781ffff`

## Record 2137

R3 — neom.drv. Addresses: `{"entry_rva": 6041, "guard_rva": 38544, "native_rva": 38672, "fallback_rva": 38682, "resume_rva": 6046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 184]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e97380ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e98480ffff`

## Record 2138

R3 — neom.drv. Addresses: `{"entry_rva": 6048, "guard_rva": 38700, "native_rva": 38828, "fallback_rva": 38839, "resume_rva": 6054}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 185]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd7fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef7fffff`

## Record 2139

R3 — neom.drv. Addresses: `{"entry_rva": 6077, "guard_rva": 38860, "native_rva": 38988, "fallback_rva": 38998, "resume_rva": 6082}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 186]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e95b7fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e96c7fffff`

## Record 2140

R3 — neom.drv. Addresses: `{"entry_rva": 6084, "guard_rva": 39016, "native_rva": 39144, "fallback_rva": 39155, "resume_rva": 6090}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 187]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c57effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d77effff`

## Record 2141

R3 — neom.drv. Addresses: `{"entry_rva": 6113, "guard_rva": 39176, "native_rva": 39304, "fallback_rva": 39314, "resume_rva": 6118}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 188]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9437effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9547effff`

## Record 2142

R3 — neom.drv. Addresses: `{"entry_rva": 6120, "guard_rva": 39332, "native_rva": 39460, "fallback_rva": 39471, "resume_rva": 6126}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 189]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad7dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf7dffff`

## Record 2143

R3 — neom.drv. Addresses: `{"entry_rva": 6149, "guard_rva": 39492, "native_rva": 39620, "fallback_rva": 39630, "resume_rva": 6154}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 190]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e92b7dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e93c7dffff`

## Record 2144

R3 — neom.drv. Addresses: `{"entry_rva": 6156, "guard_rva": 39648, "native_rva": 39776, "fallback_rva": 39787, "resume_rva": 6162}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 191]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9957cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a77cffff`

## Record 2145

R3 — neom.drv. Addresses: `{"entry_rva": 6185, "guard_rva": 39808, "native_rva": 39936, "fallback_rva": 39946, "resume_rva": 6190}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 192]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9137cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9247cffff`

## Record 2146

R3 — neom.drv. Addresses: `{"entry_rva": 6192, "guard_rva": 39964, "native_rva": 40092, "fallback_rva": 40103, "resume_rva": 6198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 193]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d7bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f7bffff`

## Record 2147

R3 — neom.drv. Addresses: `{"entry_rva": 6221, "guard_rva": 40124, "native_rva": 40252, "fallback_rva": 40262, "resume_rva": 6226}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 194]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9fb7affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e90c7bffff`

## Record 2148

R3 — neom.drv. Addresses: `{"entry_rva": 6228, "guard_rva": 40280, "native_rva": 40408, "fallback_rva": 40419, "resume_rva": 6234}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 195]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9657affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9777affff`

## Record 2149

R3 — neom.drv. Addresses: `{"entry_rva": 6257, "guard_rva": 40440, "native_rva": 40568, "fallback_rva": 40578, "resume_rva": 6262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 196]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9e379ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9f479ffff`

## Record 2150

R3 — neom.drv. Addresses: `{"entry_rva": 6264, "guard_rva": 40596, "native_rva": 40724, "fallback_rva": 40735, "resume_rva": 6270}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 197]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d79ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f79ffff`

## Record 2151

R3 — neom.drv. Addresses: `{"entry_rva": 6293, "guard_rva": 40756, "native_rva": 40884, "fallback_rva": 40894, "resume_rva": 6298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 198]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9cb78ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9dc78ffff`

## Record 2152

R3 — neom.drv. Addresses: `{"entry_rva": 6300, "guard_rva": 40912, "native_rva": 41040, "fallback_rva": 41051, "resume_rva": 6306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 199]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93578ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94778ffff`

## Record 2153

R3 — neom.drv. Addresses: `{"entry_rva": 6329, "guard_rva": 41072, "native_rva": 41200, "fallback_rva": 41210, "resume_rva": 6334}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 200]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9b377ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9c477ffff`

## Record 2154

R3 — neom.drv. Addresses: `{"entry_rva": 6336, "guard_rva": 41228, "native_rva": 41356, "fallback_rva": 41367, "resume_rva": 6342}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 201]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91d77ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92f77ffff`

## Record 2155

R3 — neom.drv. Addresses: `{"entry_rva": 6365, "guard_rva": 41388, "native_rva": 41516, "fallback_rva": 41526, "resume_rva": 6370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 202]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e99b76ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9ac76ffff`

## Record 2156

R3 — neom.drv. Addresses: `{"entry_rva": 6372, "guard_rva": 41544, "native_rva": 41672, "fallback_rva": 41683, "resume_rva": 6378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 203]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90576ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91776ffff`

## Record 2157

R3 — neom.drv. Addresses: `{"entry_rva": 6401, "guard_rva": 41704, "native_rva": 41832, "fallback_rva": 41842, "resume_rva": 6406}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 204]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e98375ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e99475ffff`

## Record 2158

R3 — neom.drv. Addresses: `{"entry_rva": 6408, "guard_rva": 41860, "native_rva": 41988, "fallback_rva": 41999, "resume_rva": 6414}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 205]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ed74ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ff74ffff`

## Record 2159

R3 — neom.drv. Addresses: `{"entry_rva": 6437, "guard_rva": 42020, "native_rva": 42148, "fallback_rva": 42158, "resume_rva": 6442}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 206]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e96b74ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e97c74ffff`

## Record 2160

R3 — neom.drv. Addresses: `{"entry_rva": 6444, "guard_rva": 42176, "native_rva": 42304, "fallback_rva": 42315, "resume_rva": 6450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 207]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d573ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e773ffff`

## Record 2161

R3 — neom.drv. Addresses: `{"entry_rva": 6481, "guard_rva": 42336, "native_rva": 42464, "fallback_rva": 42474, "resume_rva": 6486}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 208]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e95b73ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e96c73ffff`

## Record 2162

R3 — neom.drv. Addresses: `{"entry_rva": 6488, "guard_rva": 42492, "native_rva": 42620, "fallback_rva": 42631, "resume_rva": 6494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 209]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c572ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d772ffff`

## Record 2163

R3 — neom.drv. Addresses: `{"entry_rva": 6517, "guard_rva": 42652, "native_rva": 42780, "fallback_rva": 42790, "resume_rva": 6522}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 210]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e94372ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e95472ffff`

## Record 2164

R3 — neom.drv. Addresses: `{"entry_rva": 6524, "guard_rva": 42808, "native_rva": 42936, "fallback_rva": 42947, "resume_rva": 6530}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 211]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad71ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf71ffff`

## Record 2165

R3 — neom.drv. Addresses: `{"entry_rva": 6553, "guard_rva": 42968, "native_rva": 43096, "fallback_rva": 43106, "resume_rva": 6558}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 212]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e92b71ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e93c71ffff`

## Record 2166

R3 — neom.drv. Addresses: `{"entry_rva": 6560, "guard_rva": 43124, "native_rva": 43252, "fallback_rva": 43263, "resume_rva": 6566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 213]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99570ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a770ffff`

## Record 2167

R3 — neom.drv. Addresses: `{"entry_rva": 6589, "guard_rva": 43284, "native_rva": 43412, "fallback_rva": 43422, "resume_rva": 6594}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 214]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e91370ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e92470ffff`

## Record 2168

R3 — neom.drv. Addresses: `{"entry_rva": 6596, "guard_rva": 43440, "native_rva": 43568, "fallback_rva": 43579, "resume_rva": 6602}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 215]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d6fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f6fffff`

## Record 2169

R3 — neom.drv. Addresses: `{"entry_rva": 6625, "guard_rva": 43600, "native_rva": 43728, "fallback_rva": 43738, "resume_rva": 6630}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 216]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9fb6effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e90c6fffff`

## Record 2170

R3 — neom.drv. Addresses: `{"entry_rva": 6632, "guard_rva": 43756, "native_rva": 43884, "fallback_rva": 43895, "resume_rva": 6638}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 217]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9656effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9776effff`

## Record 2171

R3 — neom.drv. Addresses: `{"entry_rva": 6661, "guard_rva": 43916, "native_rva": 44044, "fallback_rva": 44054, "resume_rva": 6666}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 218]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9e36dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9f46dffff`

## Record 2172

R3 — neom.drv. Addresses: `{"entry_rva": 6668, "guard_rva": 44072, "native_rva": 44200, "fallback_rva": 44211, "resume_rva": 6674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 219]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d6dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f6dffff`

## Record 2173

R3 — neom.drv. Addresses: `{"entry_rva": 6697, "guard_rva": 44232, "native_rva": 44360, "fallback_rva": 44370, "resume_rva": 6702}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 220]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9cb6cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9dc6cffff`

## Record 2174

R3 — neom.drv. Addresses: `{"entry_rva": 6704, "guard_rva": 44388, "native_rva": 44516, "fallback_rva": 44527, "resume_rva": 6710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 221]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9356cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9476cffff`

## Record 2175

R3 — neom.drv. Addresses: `{"entry_rva": 6733, "guard_rva": 44548, "native_rva": 44676, "fallback_rva": 44686, "resume_rva": 6738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 222]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9b36bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9c46bffff`

## Record 2176

R3 — neom.drv. Addresses: `{"entry_rva": 6740, "guard_rva": 44704, "native_rva": 44832, "fallback_rva": 44843, "resume_rva": 6746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 223]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91d6bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92f6bffff`

## Record 2177

R3 — neom.drv. Addresses: `{"entry_rva": 6769, "guard_rva": 44864, "native_rva": 44992, "fallback_rva": 45002, "resume_rva": 6774}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 224]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e99b6affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9ac6affff`

## Record 2178

R3 — neom.drv. Addresses: `{"entry_rva": 6776, "guard_rva": 45020, "native_rva": 45148, "fallback_rva": 45159, "resume_rva": 6782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 225]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9056affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9176affff`

## Record 2179

R3 — neom.drv. Addresses: `{"entry_rva": 6805, "guard_rva": 45180, "native_rva": 45308, "fallback_rva": 45318, "resume_rva": 6810}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 226]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e98369ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e99469ffff`

## Record 2180

R3 — neom.drv. Addresses: `{"entry_rva": 6812, "guard_rva": 45336, "native_rva": 45464, "fallback_rva": 45475, "resume_rva": 6818}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 227]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ed68ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ff68ffff`

## Record 2181

R3 — neom.drv. Addresses: `{"entry_rva": 6841, "guard_rva": 45496, "native_rva": 45624, "fallback_rva": 45634, "resume_rva": 6846}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 228]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e96b68ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e97c68ffff`

## Record 2182

R3 — neom.drv. Addresses: `{"entry_rva": 6848, "guard_rva": 45652, "native_rva": 45780, "fallback_rva": 45791, "resume_rva": 6854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 229]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d567ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e767ffff`

## Record 2183

R3 — neom.drv. Addresses: `{"entry_rva": 6877, "guard_rva": 45812, "native_rva": 45940, "fallback_rva": 45950, "resume_rva": 6882}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 230]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e95367ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e96467ffff`

## Record 2184

R3 — neom.drv. Addresses: `{"entry_rva": 6884, "guard_rva": 45968, "native_rva": 46096, "fallback_rva": 46107, "resume_rva": 6890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 231]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bd66ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cf66ffff`

## Record 2185

R3 — neom.drv. Addresses: `{"entry_rva": 6913, "guard_rva": 46128, "native_rva": 46256, "fallback_rva": 46266, "resume_rva": 6918}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 232]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e93b66ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e94c66ffff`

## Record 2186

R3 — neom.drv. Addresses: `{"entry_rva": 6920, "guard_rva": 46284, "native_rva": 46412, "fallback_rva": 46423, "resume_rva": 6926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 233]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a565ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b765ffff`

## Record 2187

R3 — neom.drv. Addresses: `{"entry_rva": 6949, "guard_rva": 46444, "native_rva": 46572, "fallback_rva": 46582, "resume_rva": 6954}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 234]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e92365ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e93465ffff`

## Record 2188

R3 — neom.drv. Addresses: `{"entry_rva": 6956, "guard_rva": 46600, "native_rva": 46728, "fallback_rva": 46739, "resume_rva": 6962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 235]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98d64ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99f64ffff`

## Record 2189

R3 — neom.drv. Addresses: `{"entry_rva": 6985, "guard_rva": 46760, "native_rva": 46888, "fallback_rva": 46898, "resume_rva": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 236]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e90b64ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e91c64ffff`

## Record 2190

R3 — neom.drv. Addresses: `{"entry_rva": 6992, "guard_rva": 46916, "native_rva": 47044, "fallback_rva": 47055, "resume_rva": 6998}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 237]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97563ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98763ffff`

## Record 2191

R3 — neom.drv. Addresses: `{"entry_rva": 7021, "guard_rva": 47076, "native_rva": 47204, "fallback_rva": 47214, "resume_rva": 7026}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 238]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9f362ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e90463ffff`

## Record 2192

R3 — neom.drv. Addresses: `{"entry_rva": 7028, "guard_rva": 47232, "native_rva": 47360, "fallback_rva": 47371, "resume_rva": 7034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 239]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95d62ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96f62ffff`

## Record 2193

R3 — neom.drv. Addresses: `{"entry_rva": 7085, "guard_rva": 47392, "native_rva": 47520, "fallback_rva": 47532, "resume_rva": 7092}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 240]`.

original_span: `0fc8d3ea660b03`
fallback_hex: `9c86e0c1c01086e09dd3ea660b03e9f561ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc8d3ea660b03e90862ffff`

## Record 2194

R3 — neom.drv. Addresses: `{"entry_rva": 7092, "guard_rva": 47552, "native_rva": 47680, "fallback_rva": 47691, "resume_rva": 7098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[0, "segments", 0, "sites", 241]`.

original_span: `0fca660b141f`
fallback_hex: `9c86f2c1c21086f29d660b141fe95d61ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca660b141fe96f61ffff`

## Record 2195

R3 — dibeng.dll. Addresses: `{"entry_rva": 13556, "guard_rva": 57072, "native_rva": 57200, "fallback_rva": 57212, "resume_rva": 13563}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 0]`.

original_span: `0fc88b0683ee04`
fallback_hex: `9c86e0c1c01086e09d8b0683ee04e96c55ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b0683ee04e97f55ffff`

## Record 2196

R3 — dibeng.dll. Addresses: `{"entry_rva": 13563, "guard_rva": 57232, "native_rva": 57360, "fallback_rva": 57372, "resume_rva": 13570}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 1]`.

original_span: `0fc88b1e83c604`
fallback_hex: `9c86e0c1c01086e09d8b1e83c604e9d354ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b1e83c604e9e654ffff`

## Record 2197

R3 — dibeng.dll. Addresses: `{"entry_rva": 13594, "guard_rva": 57392, "native_rva": 57520, "fallback_rva": 57532, "resume_rva": 13601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 2]`.

original_span: `0fcb8b1e83ee04`
fallback_hex: `9c86fbc1c31086fb9d8b1e83ee04e95254ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b1e83ee04e96554ffff`

## Record 2198

R3 — dibeng.dll. Addresses: `{"entry_rva": 13601, "guard_rva": 57552, "native_rva": 57680, "fallback_rva": 57690, "resume_rva": 13606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 3]`.

original_span: `0fcb668b06`
fallback_hex: `9c86fbc1c31086fb9d668b06e9bb53ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b06e9cc53ffff`

## Record 2199

R3 — dibeng.dll. Addresses: `{"entry_rva": 13635, "guard_rva": 57708, "native_rva": 57836, "fallback_rva": 57846, "resume_rva": 13640}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 4]`.

original_span: `0fc8668b06`
fallback_hex: `9c86e0c1c01086e09d668b06e94153ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b06e95253ffff`

## Record 2200

R3 — dibeng.dll. Addresses: `{"entry_rva": 13643, "guard_rva": 57864, "native_rva": 57992, "fallback_rva": 58002, "resume_rva": 13648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 5]`.

original_span: `0fc8668b1e`
fallback_hex: `9c86e0c1c01086e09d668b1ee9ad52ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b1ee9be52ffff`

## Record 2201

R3 — dibeng.dll. Addresses: `{"entry_rva": 13677, "guard_rva": 58020, "native_rva": 58148, "fallback_rva": 58158, "resume_rva": 13682}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 6]`.

original_span: `0fcb668b1e`
fallback_hex: `9c86fbc1c31086fb9d668b1ee93352ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b1ee94452ffff`

## Record 2202

R3 — dibeng.dll. Addresses: `{"entry_rva": 13685, "guard_rva": 58176, "native_rva": 58304, "fallback_rva": 58316, "resume_rva": 13692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 7]`.

original_span: `0fcb8b0683c604`
fallback_hex: `9c86fbc1c31086fb9d8b0683c604e99d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b0683c604e9b051ffff`

## Record 2203

R3 — dibeng.dll. Addresses: `{"entry_rva": 13732, "guard_rva": 58336, "native_rva": 58464, "fallback_rva": 58475, "resume_rva": 13738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 8]`.

original_span: `0fc80facd808`
fallback_hex: `9c86e0c1c01086e09d0facd808e92d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80facd808e93f51ffff`

## Record 2204

R3 — dibeng.dll. Addresses: `{"entry_rva": 13749, "guard_rva": 58496, "native_rva": 58624, "fallback_rva": 58634, "resume_rva": 13754}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[1, "segments", 0, "sites", 9]`.

original_span: `0fc8dd3306`
fallback_hex: `9c86e0c1c01086e09ddd3306e99f50ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8dd3306e9b050ffff`

## Record 2493

R3 — smc8100w.vxd. Addresses: `{"address": "0xdae1"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[0]`.

original_instruction: `bswap edx`

## Record 2494

R3 — smc8100w.vxd. Addresses: `{"address": "0xdf57"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[1]`.

original_instruction: `bswap edx`

## Record 2495

R3 — t20n3.vxd. Addresses: `{"address": "0x24d0"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[2]`.

original_instruction: `bswap eax`

## Record 2496

R3 — t20n3.vxd. Addresses: `{"address": "0x24e4"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[3]`.

original_instruction: `bswap eax`

## Record 2497

R3 — t20n3.vxd. Addresses: `{"address": "0x2b06"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[4]`.

original_instruction: `bswap eax`

## Record 2498

R3 — t20n3.vxd. Addresses: `{"address": "0x2fdc"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[5]`.

original_instruction: `bswap eax`

## Record 2499

R3 — t30n3.vxd. Addresses: `{"address": "0x2430"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[6]`.

original_instruction: `bswap eax`

## Record 2500

R3 — t30n3.vxd. Addresses: `{"address": "0x2444"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[7]`.

original_instruction: `bswap eax`

## Record 2501

R3 — t30n3.vxd. Addresses: `{"address": "0x2a66"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[8]`.

original_instruction: `bswap eax`

## Record 2502

R3 — t30n3.vxd. Addresses: `{"address": "0x2f3c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[9]`.

original_instruction: `bswap eax`

## Record 2503

R3 — not identified in this record. Addresses: `{"address": "0x20e65"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[10]`.

original_instruction: `bswap edi`

## Record 2504

R3 — ctndw.vxd. Addresses: `{"address": "0x5b00"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[11]`.

original_instruction: `bswap eax`

## Record 2505

R3 — ctndw.vxd. Addresses: `{"address": "0x6aac"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[12]`.

original_instruction: `bswap eax`

## Record 2506

R3 — ctndw.vxd. Addresses: `{"address": "0x6efa"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[13]`.

original_instruction: `bswap eax`

## Record 2507

R3 — octk32.vxd. Addresses: `{"address": "0x32bb"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[14]`.

original_instruction: `bswap eax`

## Record 2508

R3 — octk32.vxd. Addresses: `{"address": "0x3b9f"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[15]`.

original_instruction: `bswap eax`

## Record 2509

R3 — octk32.vxd. Addresses: `{"address": "0x3c03"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[16]`.

original_instruction: `bswap eax`

## Record 2510

R3 — octk32.vxd. Addresses: `{"address": "0x3e05"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[17]`.

original_instruction: `bswap esp`

## Record 2511

R3 — octk32.vxd. Addresses: `{"address": "0x6365"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[18]`.

original_instruction: `bswap eax`

## Record 2512

R3 — vpicd.vxd. Addresses: `{"address": "0x62"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[19]`.

original_instruction: `bswap ebp`

## Record 2513

R3 — vpicd.vxd. Addresses: `{"address": "0x314"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[20]`.

original_instruction: `bswap ebp`

## Record 2514

R3 — vtdapi.vxd. Addresses: `{"address": "0x1ec"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[21]`.

original_instruction: `bswap ebp`

## Record 2515

R3 — unimodem.vxd. Addresses: `{"address": "0x3df"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[22]`.

original_instruction: `bswap ebp`

## Record 2559

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7232, "guard_rva": 52416, "native_rva": 52544, "fallback_rva": 52554, "resume_rva": 7237}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 0]`.

original_span: `8b45a80fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a80fc8e9fb4effff`

## Record 2560

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7379, "guard_rva": 52576, "native_rva": 52704, "fallback_rva": 52714, "resume_rva": 7384}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ee4effff`

## Record 2561

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7314, "guard_rva": 52736, "native_rva": 52736, "fallback_rva": 52736, "resume_rva": 7325}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 2]`.

original_span: `8b45f089028b45f4894204`
guard_hex: ``
native_hex: `8b45f089028b45f4894204e98d4effff`

## Record 2562

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7427, "guard_rva": 52752, "native_rva": 52880, "fallback_rva": 52887, "resume_rva": 7429}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 3]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e96e4effff`

## Record 2563

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7473, "guard_rva": 52912, "native_rva": 53040, "fallback_rva": 53050, "resume_rva": 7478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 4]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fc4dffff`

## Record 2564

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7452, "guard_rva": 53072, "native_rva": 53072, "fallback_rva": 53072, "resume_rva": 7464}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 5]`.

original_span: `d1e98b44011089450c8b450c`
guard_hex: ``
native_hex: `d1e98b44011089450c8b450ce9c74dffff`

## Record 2565

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7505, "guard_rva": 53104, "native_rva": 53232, "fallback_rva": 53239, "resume_rva": 7507}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 6]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e95c4dffff`

## Record 2566

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7545, "guard_rva": 53264, "native_rva": 53392, "fallback_rva": 53402, "resume_rva": 7550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 7]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9e44cffff`

## Record 2567

R3 — 1394bus.sys. Addresses: `{"entry_rva": 11581, "guard_rva": 53424, "native_rva": 53552, "fallback_rva": 53562, "resume_rva": 11586}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 8]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9085cffff`

## Record 2568

R3 — 1394bus.sys. Addresses: `{"entry_rva": 11663, "guard_rva": 53584, "native_rva": 53712, "fallback_rva": 53722, "resume_rva": 11668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 9]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9ba5bffff`

## Record 2569

R3 — 1394bus.sys. Addresses: `{"entry_rva": 16807, "guard_rva": 53744, "native_rva": 53872, "fallback_rva": 53882, "resume_rva": 16812}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 10]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9326fffff`

## Record 2570

R3 — 1394bus.sys. Addresses: `{"entry_rva": 17480, "guard_rva": 53904, "native_rva": 54032, "fallback_rva": 54042, "resume_rva": 17485}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 11]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e93371ffff`

## Record 2571

R3 — 1394bus.sys. Addresses: `{"entry_rva": 18247, "guard_rva": 54064, "native_rva": 54192, "fallback_rva": 54202, "resume_rva": 18252}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 12]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e99273ffff`

## Record 2572

R3 — 1394bus.sys. Addresses: `{"entry_rva": 27365, "guard_rva": 54224, "native_rva": 54352, "fallback_rva": 54362, "resume_rva": 27370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 13]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e99096ffff`

## Record 2573

R3 — 1394bus.sys. Addresses: `{"entry_rva": 27454, "guard_rva": 54384, "native_rva": 54512, "fallback_rva": 54522, "resume_rva": 27459}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 14]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94996ffff`

## Record 2574

R3 — 1394bus.sys. Addresses: `{"entry_rva": 27566, "guard_rva": 54544, "native_rva": 54672, "fallback_rva": 54682, "resume_rva": 27571}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 15]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e91996ffff`

## Record 2575

R3 — 1394bus.sys. Addresses: `{"entry_rva": 27646, "guard_rva": 54704, "native_rva": 54832, "fallback_rva": 54842, "resume_rva": 27651}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 16]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9c995ffff`

## Record 2576

R3 — 1394bus.sys. Addresses: `{"entry_rva": 27668, "guard_rva": 54864, "native_rva": 54992, "fallback_rva": 55002, "resume_rva": 27673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 17]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e93f95ffff`

## Record 2577

R3 — 1394bus.sys. Addresses: `{"entry_rva": 28795, "guard_rva": 55024, "native_rva": 55152, "fallback_rva": 55162, "resume_rva": 28800}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 18]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90699ffff`

## Record 2578

R3 — 1394bus.sys. Addresses: `{"entry_rva": 28811, "guard_rva": 55184, "native_rva": 55312, "fallback_rva": 55322, "resume_rva": 28816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 19]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e97698ffff`

## Record 2579

R3 — 1394bus.sys. Addresses: `{"entry_rva": 28893, "guard_rva": 55344, "native_rva": 55472, "fallback_rva": 55482, "resume_rva": 28898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 20]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92898ffff`

## Record 2580

R3 — 1394bus.sys. Addresses: `{"entry_rva": 28917, "guard_rva": 55504, "native_rva": 55632, "fallback_rva": 55642, "resume_rva": 28922}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "sites", 21]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9a097ffff`

## Record 2581

R3 — 1394bus.sys. Addresses: `{"rva": 7232}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 0]`.

fallback_hex: `8b45a89c86e0c1c01086e09de9ea4effff`

## Record 2582

R3 — 1394bus.sys. Addresses: `{"rva": 7379}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 1]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9dd4effff`

## Record 2583

R3 — 1394bus.sys. Addresses: `{"rva": 7314}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 2]`.

fallback_hex: `8b45f089028b45f4894204e98d4effff`

## Record 2584

R3 — 1394bus.sys. Addresses: `{"rva": 7427, "bridge_rva": 7319}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 3]`.

fallback_hex: `9c86e0c1c01086e09de9604effff`

## Record 2585

R3 — 1394bus.sys. Addresses: `{"rva": 7473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 4]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9eb4dffff`

## Record 2586

R3 — 1394bus.sys. Addresses: `{"rva": 7452}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 5]`.

fallback_hex: `d1e98b44011089450c8b450ce9c74dffff`

## Record 2587

R3 — 1394bus.sys. Addresses: `{"rva": 7505, "bridge_rva": 7457}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 6]`.

fallback_hex: `9c86e0c1c01086e09de94e4dffff`

## Record 2588

R3 — 1394bus.sys. Addresses: `{"rva": 7545}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 7]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9d34cffff`

## Record 2589

R3 — 1394bus.sys. Addresses: `{"rva": 11581}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 8]`.

fallback_hex: `8b45109c86e0c1c01086e09de9f75bffff`

## Record 2590

R3 — 1394bus.sys. Addresses: `{"rva": 11663}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 9]`.

fallback_hex: `8b45109c86e0c1c01086e09de9a95bffff`

## Record 2591

R3 — 1394bus.sys. Addresses: `{"rva": 16807}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 10]`.

fallback_hex: `8b45089c86e0c1c01086e09de9216fffff`

## Record 2592

R3 — 1394bus.sys. Addresses: `{"rva": 17480}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 11]`.

fallback_hex: `8b45089c86e0c1c01086e09de92271ffff`

## Record 2593

R3 — 1394bus.sys. Addresses: `{"rva": 18247}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 12]`.

fallback_hex: `8b45089c86e0c1c01086e09de98173ffff`

## Record 2594

R3 — 1394bus.sys. Addresses: `{"rva": 27365}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 13]`.

fallback_hex: `8b450c9c86e0c1c01086e09de97f96ffff`

## Record 2595

R3 — 1394bus.sys. Addresses: `{"rva": 27454}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 14]`.

fallback_hex: `8b450c9c86e0c1c01086e09de93896ffff`

## Record 2596

R3 — 1394bus.sys. Addresses: `{"rva": 27566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 15]`.

fallback_hex: `8b450c9c86e0c1c01086e09de90896ffff`

## Record 2597

R3 — 1394bus.sys. Addresses: `{"rva": 27646}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 16]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9b895ffff`

## Record 2598

R3 — 1394bus.sys. Addresses: `{"rva": 27668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 17]`.

fallback_hex: `8b450c9c86e0c1c01086e09de92e95ffff`

## Record 2599

R3 — 1394bus.sys. Addresses: `{"rva": 28795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 18]`.

fallback_hex: `8b45089c86e0c1c01086e09de9f598ffff`

## Record 2600

R3 — 1394bus.sys. Addresses: `{"rva": 28811}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 19]`.

fallback_hex: `8b45089c86e0c1c01086e09de96598ffff`

## Record 2601

R3 — 1394bus.sys. Addresses: `{"rva": 28893}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 20]`.

fallback_hex: `8b45089c86e0c1c01086e09de91798ffff`

## Record 2602

R3 — 1394bus.sys. Addresses: `{"rva": 28917}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[0, "new_changes", 21]`.

fallback_hex: `8b45089c86e0c1c01086e09de98f97ffff`

## Record 2603

R3 — aha894x.sys. Addresses: `{"entry_rva": 23709, "guard_rva": 48240, "native_rva": 48368, "fallback_rva": 48378, "resume_rva": 23714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[1, "sites", 0]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9a89fffff`

## Record 2604

R3 — aha894x.sys. Addresses: `{"entry_rva": 23766, "guard_rva": 48400, "native_rva": 48528, "fallback_rva": 48538, "resume_rva": 23771}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[1, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9419fffff`

## Record 2605

R3 — aha894x.sys. Addresses: `{"rva": 23709}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[1, "new_changes", 0]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9979fffff`

## Record 2606

R3 — aha894x.sys. Addresses: `{"rva": 23766}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[1, "new_changes", 1]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9309fffff`

## Record 2607

R3 — ohci1394.sys. Addresses: `{"entry_rva": 14349, "guard_rva": 37728, "native_rva": 37856, "fallback_rva": 37866, "resume_rva": 14354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 0]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e928a4ffff`

## Record 2608

R3 — ohci1394.sys. Addresses: `{"entry_rva": 14438, "guard_rva": 37888, "native_rva": 38016, "fallback_rva": 38026, "resume_rva": 14443}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 1]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e9e1a3ffff`

## Record 2609

R3 — ohci1394.sys. Addresses: `{"entry_rva": 14726, "guard_rva": 38048, "native_rva": 38176, "fallback_rva": 38186, "resume_rva": 14731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 2]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e961a4ffff`

## Record 2610

R3 — ohci1394.sys. Addresses: `{"entry_rva": 24901, "guard_rva": 38208, "native_rva": 38336, "fallback_rva": 38346, "resume_rva": 24906}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 3]`.

original_span: `8b45e40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45e40fc8e980cbffff`

## Record 2611

R3 — ohci1394.sys. Addresses: `{"entry_rva": 25066, "guard_rva": 38368, "native_rva": 38496, "fallback_rva": 38506, "resume_rva": 25071}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 4]`.

original_span: `8b45e40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45e40fc8e985cbffff`

## Record 2612

R3 — ohci1394.sys. Addresses: `{"entry_rva": 25448, "guard_rva": 38528, "native_rva": 38656, "fallback_rva": 38666, "resume_rva": 25453}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 5]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e963ccffff`

## Record 2613

R3 — ohci1394.sys. Addresses: `{"entry_rva": 25477, "guard_rva": 38688, "native_rva": 38816, "fallback_rva": 38826, "resume_rva": 25482}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "sites", 6]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9e0cbffff`

## Record 2614

R3 — ohci1394.sys. Addresses: `{"rva": 14349}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 0]`.

fallback_hex: `8b45f49c86e0c1c01086e09de917a4ffff`

## Record 2615

R3 — ohci1394.sys. Addresses: `{"rva": 14438}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 1]`.

fallback_hex: `8b45f49c86e0c1c01086e09de9d0a3ffff`

## Record 2616

R3 — ohci1394.sys. Addresses: `{"rva": 14726}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 2]`.

fallback_hex: `8b45f09c86e0c1c01086e09de950a4ffff`

## Record 2617

R3 — ohci1394.sys. Addresses: `{"rva": 24901}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 3]`.

fallback_hex: `8b45e49c86e0c1c01086e09de96fcbffff`

## Record 2618

R3 — ohci1394.sys. Addresses: `{"rva": 25066}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 4]`.

fallback_hex: `8b45e49c86e0c1c01086e09de974cbffff`

## Record 2619

R3 — ohci1394.sys. Addresses: `{"rva": 25448}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 5]`.

fallback_hex: `8b450c9c86e0c1c01086e09de952ccffff`

## Record 2620

R3 — ohci1394.sys. Addresses: `{"rva": 25477}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[2, "new_changes", 6]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9cfcbffff`

## Record 2621

R3 — l3codeca.acm. Addresses: `{"entry_rva": 120461, "guard_rva": 636416, "native_rva": 636544, "fallback_rva": 636558, "resume_rva": 120470}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[3, "sites", 0]`.

original_span: `8b149d50b762780fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb30`
native_hex: `8b149d50b762780fcae90820f8ff`

## Record 2622

R3 — l3codeca.acm. Addresses: `{"rva": 120461}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[3, "new_changes", 0]`.

fallback_hex: `8b149d50b762789c86f2c1c21086f29de9f31ff8ff`

## Record 2823

R3 — acpi.sys. Addresses: `{"entry_rva": 9271, "guard_rva": 86592, "native_rva": 86720, "fallback_rva": 86747, "resume_rva": 9289}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[15, "sites", 0]`.

original_span: `8bd083e2fe0fbaea0183d200f00fb11175ee`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb3d`
native_hex: `8bd083e2fe0fbaea0183d200f00fb1110f85eaffffffe96ed1feff`

## Record 2824

R3 — acpi.sys. Addresses: `{"rva": 9271}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[15, "new_changes", 0]`.

fallback_hex: `9cfa8b0189c283e2fe0fbaea0183d20052871189d05a39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de935d1feff`

## Record 2829

R3 — smc8100w.vxd. Addresses: `{"offset": "0xdae1"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[0, "sites", 0]`.

instruction: `bswap edx`

## Record 2830

R3 — smc8100w.vxd. Addresses: `{"offset": "0xdf57"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[0, "sites", 1]`.

instruction: `bswap edx`

## Record 2831

R3 — t20n3.vxd. Addresses: `{"offset": "0x24d0"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[1, "sites", 0]`.

instruction: `bswap eax`

## Record 2832

R3 — t20n3.vxd. Addresses: `{"offset": "0x24e4"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[1, "sites", 1]`.

instruction: `bswap eax`

## Record 2833

R3 — t20n3.vxd. Addresses: `{"offset": "0x2b06"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[1, "sites", 2]`.

instruction: `bswap eax`

## Record 2834

R3 — t20n3.vxd. Addresses: `{"offset": "0x2fdc"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[1, "sites", 3]`.

instruction: `bswap eax`

## Record 2835

R3 — t30n3.vxd. Addresses: `{"offset": "0x2430"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[2, "sites", 0]`.

instruction: `bswap eax`

## Record 2836

R3 — t30n3.vxd. Addresses: `{"offset": "0x2444"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[2, "sites", 1]`.

instruction: `bswap eax`

## Record 2837

R3 — t30n3.vxd. Addresses: `{"offset": "0x2a66"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[2, "sites", 2]`.

instruction: `bswap eax`

## Record 2838

R3 — t30n3.vxd. Addresses: `{"offset": "0x2f3c"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[2, "sites", 3]`.

instruction: `bswap eax`

## Record 2839

R3 — not identified in this record. Addresses: `{"offset": "0x20e65"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[3, "sites", 0]`.

instruction: `bswap edi`

## Record 2840

R3 — ctndw.vxd. Addresses: `{"offset": "0x5b00"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[4, "sites", 0]`.

instruction: `bswap eax`

## Record 2841

R3 — ctndw.vxd. Addresses: `{"offset": "0x6aac"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[4, "sites", 1]`.

instruction: `bswap eax`

## Record 2842

R3 — ctndw.vxd. Addresses: `{"offset": "0x6efa"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[4, "sites", 2]`.

instruction: `bswap eax`

## Record 2843

R3 — octk32.vxd. Addresses: `{"offset": "0x32bb"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[5, "sites", 0]`.

instruction: `bswap eax`

## Record 2844

R3 — octk32.vxd. Addresses: `{"offset": "0x3b9f"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[5, "sites", 1]`.

instruction: `bswap eax`

## Record 2845

R3 — octk32.vxd. Addresses: `{"offset": "0x3c03"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[5, "sites", 2]`.

instruction: `bswap eax`

## Record 2846

R3 — octk32.vxd. Addresses: `{"offset": "0x3e05"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[5, "sites", 3]`.

instruction: `bswap esp`

## Record 2847

R3 — octk32.vxd. Addresses: `{"offset": "0x6365"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[5, "sites", 4]`.

instruction: `bswap eax`

## Record 2848

R3 — vpicd.vxd. Addresses: `{"offset": "0x62"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[6, "sites", 0]`.

instruction: `bswap ebp`

## Record 2849

R3 — vpicd.vxd. Addresses: `{"offset": "0x314"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[6, "sites", 1]`.

instruction: `bswap ebp`

## Record 2850

R3 — vtdapi.vxd. Addresses: `{"offset": "0x1ec"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[7, "sites", 0]`.

instruction: `bswap ebp`

## Record 2851

R3 — unimodem.vxd. Addresses: `{"offset": "0x3df"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[8, "sites", 0]`.

instruction: `bswap ebp`

## Record 2901

R4 — acpi.sys. Addresses: `{"head": 1426, "entry_rva": 1426, "guard_rva": 90208, "native_rva": 90336, "fallback_rva": 90346, "native_resume_rva": 1431, "resume_rva": 1450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[0, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9605f01008945fcff15b85901003945fc75e8`
fallback_hex: `9cfab9605f01008b0189c209daf009198945fc9d3945fce9a4a4feff`
body: `pushfd;cli;mov ecx,89952;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9ada4feff`

## Record 2914

R4 — acpi.sys. Addresses: `{"head": "0x592", "CAS_call": "0x59f"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 0]`.

operation: `LOCK OR`

## Record 2927

R4 — acpi.sys. Addresses: `{"head": "0x592"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 0]`.

operation: `LOCK OR`

## Record 2952

R5 — VGA.DRV. Addresses: `{"offset": "0x793"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 2953

R5 — VGA.DRV. Addresses: `{"offset": "0x7ec"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 2954

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 2955

R5 — VGA.DRV. Addresses: `{"offset": "0x7ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 2956

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 2957

R5 — VGA.DRV. Addresses: `{"offset": "0x7f0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 2958

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 2959

R5 — VGA.DRV. Addresses: `{"offset": "0x7f2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 2960

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 2961

R5 — VGA.DRV. Addresses: `{"offset": "0x7f6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2962

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 2963

R5 — VGA.DRV. Addresses: `{"offset": "0x7f8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2964

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 2965

R5 — VGA.DRV. Addresses: `{"offset": "0x7fa"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2966

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 2967

R5 — VGA.DRV. Addresses: `{"offset": "0x7fc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2968

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 2969

R5 — VGA.DRV. Addresses: `{"offset": "0x84d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 2970

R5 — VGA.DRV. Addresses: `{"offset": "0x864"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 2971

R5 — VGA.DRV. Addresses: `{"offset": "0x924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 2972

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 2973

R5 — VGA.DRV. Addresses: `{"offset": "0x926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 2974

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 2975

R5 — VGA.DRV. Addresses: `{"offset": "0xb8c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2976

R5 — VGA.DRV. Addresses: `{"offset": "0xb90"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 2977

R5 — VGA.DRV. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 2978

R5 — VGA.DRV. Addresses: `{"offset": "0xc23"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2979

R5 — VGA.DRV. Addresses: `{"offset": "0xbb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 2980

R5 — VGA.DRV. Addresses: `{"offset": "0xc34"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 2981

R5 — VGA.DRV. Addresses: `{"offset": "0xc8e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2982

R5 — VGA.DRV. Addresses: `{"offset": "0xc99"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 2983

R5 — VGA.DRV. Addresses: `{"offset": "0xc7c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 2984

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 2985

R5 — VGA.DRV. Addresses: `{"offset": "0xeb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 2986

R5 — VGA.DRV. Addresses: `{"offset": "0xed9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 2987

R5 — VGA.DRV. Addresses: `{"offset": "0xede"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 2988

R5 — VGA.DRV. Addresses: `{"offset": "0x1177"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 2989

R5 — VGA.DRV. Addresses: `{"offset": "0x118f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 2990

R5 — VGA.DRV. Addresses: `{"offset": "0x1165"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 2991

R5 — VGA.DRV. Addresses: `{"offset": "0x11f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 2992

R5 — VGA.DRV. Addresses: `{"offset": "0x13d1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 2993

R5 — VGA.DRV. Addresses: `{"offset": "0x14d5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 2994

R5 — VGA.DRV. Addresses: `{"offset": "0x1476"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 2995

R5 — VGA.DRV. Addresses: `{"offset": "0x141b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 2996

R5 — VGA.DRV. Addresses: `{"offset": "0x1841"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 2997

R5 — VGA.DRV. Addresses: `{"offset": "0x1845"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 2998

R5 — VGA.DRV. Addresses: `{"offset": "0x184d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 2999

R5 — VGA.DRV. Addresses: `{"offset": "0x184f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3000

R5 — VGA.DRV. Addresses: `{"offset": "0x189b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3001

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3002

R5 — VGA.DRV. Addresses: `{"offset": "0x189f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3003

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3004

R5 — VGA.DRV. Addresses: `{"offset": "0x18a4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3005

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3006

R5 — VGA.DRV. Addresses: `{"offset": "0x18a6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3007

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3008

R5 — VGA.DRV. Addresses: `{"offset": "0x1924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3009

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3010

R5 — VGA.DRV. Addresses: `{"offset": "0x1926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3011

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3012

R5 — VGA.DRV. Addresses: `{"offset": "0x1928"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3013

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3014

R5 — VGA.DRV. Addresses: `{"offset": "0x192a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3015

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3016

R5 — VGA.DRV. Addresses: `{"offset": "0x19a0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3017

R5 — VGA.DRV. Addresses: `{"offset": "0x19a2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3018

R5 — VGA.DRV. Addresses: `{"offset": "0x1a02"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3019

R5 — VGA.DRV. Addresses: `{"offset": "0x1a04"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3020

R5 — VGA.DRV. Addresses: `{"offset": "0x1a22"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3021

R5 — VGA.DRV. Addresses: `{"offset": "0x2893"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3022

R5 — VGA.DRV. Addresses: `{"offset": "0x9d8"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3023

R5 — VGA.DRV. Addresses: `{"offset": "0x9dd"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3024

R5 — VGA.DRV. Addresses: `{"offset": "0xbb6"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3025

R5 — VGA.DRV. Addresses: `{"offset": "0xbbb"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3026

R5 — VGA.DRV. Addresses: `{"offset": "0xca3"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3027

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3028

R5 — VGA.DRV. Addresses: `{"offset": "0xca7"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3029

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3030

R5 — VGA.DRV. Addresses: `{"offset": "0x9a"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3031

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3032

R5 — VGA.DRV. Addresses: `{"offset": "0x9c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3033

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3034

R5 — VGA.DRV. Addresses: `{"offset": "0x282"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3035

R5 — VGA.DRV. Addresses: `{"offset": "0x284"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 40]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3036

R5 — VGA.DRV. Addresses: `{"offset": "0x39c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 41]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3037

R5 — VGA.DRV. Addresses: `{"offset": "0x39e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3038

R5 — VGA.DRV. Addresses: `{"offset": "0x3ab"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 42]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3039

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3040

R5 — VGA.DRV. Addresses: `{"offset": "0x3ad"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 43]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3041

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3042

R5 — VGA.DRV. Addresses: `{"offset": "0x3af"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3043

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3044

R5 — VGA.DRV. Addresses: `{"offset": "0x3dc"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3045

R5 — VGA.DRV. Addresses: `{"offset": "0x3ea"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3046

R5 — VGA.DRV. Addresses: `{"offset": "0x40e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3047

R5 — VGA.DRV. Addresses: `{"offset": "0x41c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3048

R5 — VGA.DRV. Addresses: `{"offset": "0x43b"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 47]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3049

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3050

R5 — VGA.DRV. Addresses: `{"offset": "0x43d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 48]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3051

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3052

R5 — VGA.DRV. Addresses: `{"offset": "0x43f"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3053

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3054

R5 — VGA.DRV. Addresses: `{"offset": "0x441"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 50]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3055

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3056

R5 — VGA.DRV. Addresses: `{"offset": "0x461"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 51]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3057

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3058

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 51, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3059

R5 — VGA.DRV. Addresses: `{"offset": "0x463"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 52]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3060

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3061

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 52, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3062

R5 — VGA.DRV. Addresses: `{"offset": "0x465"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 53]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3063

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3064

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 53, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3065

R5 — VGA.DRV. Addresses: `{"offset": "0x472"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 54]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3066

R5 — VGA.DRV. Addresses: `{"offset": "0x476"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3067

R5 — VGA.DRV. Addresses: `{"offset": "0x471"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 3068

R5 — VGA.DRV. Addresses: `{"offset": "0x1db"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 55]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3069

R5 — VGA.DRV. Addresses: `{"offset": "0x92e"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3070

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3071

R5 — VGA.DRV. Addresses: `{"offset": "0x930"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3072

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3073

R5 — VGA.DRV. Addresses: `{"offset": "0x957"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3074

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3075

R5 — VGA.DRV. Addresses: `{"offset": "0x959"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 59]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3076

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3077

R5 — VGA.DRV. Addresses: `{"offset": "0x95b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 60]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3078

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3079

R5 — VGA.DRV. Addresses: `{"offset": "0x1c1"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 61]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3080

R5 — VGA.DRV. Addresses: `{"offset": "0x1d4"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3081

R5 — VGA.DRV. Addresses: `{"offset": "0x1ae"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3082

R5 — VGA.DRV. Addresses: `{"offset": "0x1b0"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3083

R5 — VGA.DRV. Addresses: `{"offset": "0x27d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 64]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3084

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3085

R5 — VGA.DRV. Addresses: `{"offset": "0x27f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 65]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3086

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3087

R5 — VGA.DRV. Addresses: `{"offset": "0x281"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 66]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3088

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3089

R5 — VGA.DRV. Addresses: `{"offset": "0x283"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3090

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3091

R5 — VGA.DRV. Addresses: `{"offset": "0x28b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 68]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3092

R5 — VGA.DRV. Addresses: `{"offset": "0x28d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3093

R5 — VGA.DRV. Addresses: `{"offset": "0x35a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3094

R5 — VGA.DRV. Addresses: `{"offset": "0x517"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 70]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3095

R5 — VGA.DRV. Addresses: `{"offset": "0x519"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3096

R5 — VGA.DRV. Addresses: `{"offset": "0x1008"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 71]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3097

R5 — VGA.DRV. Addresses: `{"offset": "0x165b"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 72]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3098

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3099

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3100

R5 — VGA.DRV. Addresses: `{"offset": "0x166c"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 73]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3101

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3102

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[0, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3103

R5 — vga.drv. Addresses: `{"offset": "0x777"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 3104

R5 — vga.drv. Addresses: `{"offset": "0x7d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3105

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3106

R5 — vga.drv. Addresses: `{"offset": "0x7d2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3107

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3108

R5 — vga.drv. Addresses: `{"offset": "0x7d4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3109

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3110

R5 — vga.drv. Addresses: `{"offset": "0x7d6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3111

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3112

R5 — vga.drv. Addresses: `{"offset": "0x7da"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3113

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3114

R5 — vga.drv. Addresses: `{"offset": "0x7dc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3115

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3116

R5 — vga.drv. Addresses: `{"offset": "0x7de"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3117

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3118

R5 — vga.drv. Addresses: `{"offset": "0x7e0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3119

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3120

R5 — vga.drv. Addresses: `{"offset": "0x831"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3121

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3122

R5 — vga.drv. Addresses: `{"offset": "0x908"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3123

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3124

R5 — vga.drv. Addresses: `{"offset": "0x90a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3125

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3126

R5 — vga.drv. Addresses: `{"offset": "0xb62"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3127

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3128

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3129

R5 — vga.drv. Addresses: `{"offset": "0xbf9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3130

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3131

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3132

R5 — vga.drv. Addresses: `{"offset": "0xc64"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3133

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3134

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3135

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3136

R5 — vga.drv. Addresses: `{"offset": "0xe93"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3137

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3138

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3139

R5 — vga.drv. Addresses: `{"offset": "0x1151"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3140

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3141

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3142

R5 — vga.drv. Addresses: `{"offset": "0x11cd"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 3143

R5 — vga.drv. Addresses: `{"offset": "0x13ad"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3144

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3145

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3146

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3147

R5 — vga.drv. Addresses: `{"offset": "0x180f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3148

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3149

R5 — vga.drv. Addresses: `{"offset": "0x181b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3150

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3151

R5 — vga.drv. Addresses: `{"offset": "0x1869"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3152

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3153

R5 — vga.drv. Addresses: `{"offset": "0x186d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3154

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3155

R5 — vga.drv. Addresses: `{"offset": "0x1872"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3156

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3157

R5 — vga.drv. Addresses: `{"offset": "0x1874"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3158

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3159

R5 — vga.drv. Addresses: `{"offset": "0x18f1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3160

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3161

R5 — vga.drv. Addresses: `{"offset": "0x18f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3162

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3163

R5 — vga.drv. Addresses: `{"offset": "0x18f5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3164

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3165

R5 — vga.drv. Addresses: `{"offset": "0x18f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3166

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3167

R5 — vga.drv. Addresses: `{"offset": "0x196c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3168

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3169

R5 — vga.drv. Addresses: `{"offset": "0x19ce"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3170

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3171

R5 — vga.drv. Addresses: `{"offset": "0x19ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3172

R5 — vga.drv. Addresses: `{"offset": "0x28c8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3173

R5 — vga.drv. Addresses: `{"offset": "0xa4f"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3174

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3175

R5 — vga.drv. Addresses: `{"offset": "0xc2d"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3176

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3177

R5 — vga.drv. Addresses: `{"offset": "0xd1a"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3178

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3179

R5 — vga.drv. Addresses: `{"offset": "0xd1e"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3180

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3181

R5 — vga.drv. Addresses: `{"offset": "0x1d8"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3182

R5 — vga.drv. Addresses: `{"offset": "0x92a"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3183

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3184

R5 — vga.drv. Addresses: `{"offset": "0x92c"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3185

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3186

R5 — vga.drv. Addresses: `{"offset": "0x953"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 40]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3187

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3188

R5 — vga.drv. Addresses: `{"offset": "0x955"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 41]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3189

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3190

R5 — vga.drv. Addresses: `{"offset": "0x957"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3191

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3192

R5 — vga.drv. Addresses: `{"offset": "0x1bf"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 43]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3193

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3194

R5 — vga.drv. Addresses: `{"offset": "0x1ac"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3195

R5 — vga.drv. Addresses: `{"offset": "0x1ae"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 45]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3196

R5 — vga.drv. Addresses: `{"offset": "0x27b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 46]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3197

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3198

R5 — vga.drv. Addresses: `{"offset": "0x27d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 47]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3199

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3200

R5 — vga.drv. Addresses: `{"offset": "0x27f"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 48]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3201

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3202

R5 — vga.drv. Addresses: `{"offset": "0x281"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3203

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3204

R5 — vga.drv. Addresses: `{"offset": "0x289"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 50]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3205

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3206

R5 — vga.drv. Addresses: `{"offset": "0x358"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 51]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3207

R5 — vga.drv. Addresses: `{"offset": "0x515"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3208

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3209

R5 — vga.drv. Addresses: `{"offset": "0x1001"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3210

R5 — vga.drv. Addresses: `{"offset": "0x1671"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3211

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3212

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3213

R5 — vga.drv. Addresses: `{"offset": "0x1682"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 55]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3214

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3215

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 55, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3216

R5 — vga.drv. Addresses: `{"offset": "0x99"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3217

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3218

R5 — vga.drv. Addresses: `{"offset": "0x9b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3219

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3220

R5 — vga.drv. Addresses: `{"offset": "0x27c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 58]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3221

R5 — vga.drv. Addresses: `{"offset": "0x27e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 59]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3222

R5 — vga.drv. Addresses: `{"offset": "0x395"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 60]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3223

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3224

R5 — vga.drv. Addresses: `{"offset": "0x3a4"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 61]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3225

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3226

R5 — vga.drv. Addresses: `{"offset": "0x3a6"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3227

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3228

R5 — vga.drv. Addresses: `{"offset": "0x3a8"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3229

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 63, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3230

R5 — vga.drv. Addresses: `{"offset": "0x3d5"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 64]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3231

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3232

R5 — vga.drv. Addresses: `{"offset": "0x407"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 65]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3233

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3234

R5 — vga.drv. Addresses: `{"offset": "0x434"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 66]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3235

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3236

R5 — vga.drv. Addresses: `{"offset": "0x436"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3237

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3238

R5 — vga.drv. Addresses: `{"offset": "0x438"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 68]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3239

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3240

R5 — vga.drv. Addresses: `{"offset": "0x43a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3241

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 69, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3242

R5 — vga.drv. Addresses: `{"offset": "0x45a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 70]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3243

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3244

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 70, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3245

R5 — vga.drv. Addresses: `{"offset": "0x45c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 71]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3246

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 71, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3247

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 71, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3248

R5 — vga.drv. Addresses: `{"offset": "0x45e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 72]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3249

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3250

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3251

R5 — vga.drv. Addresses: `{"offset": "0x46b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 73]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3252

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3253

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[1, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 3858

R5 — vga.drv. Addresses: `{"offset": "0x7d0", "file_offset": 3344}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3859

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 0, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3860

R5 — vga.drv. Addresses: `{"offset": "0x7d2", "file_offset": 3346}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3861

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3862

R5 — vga.drv. Addresses: `{"offset": "0x7d4", "file_offset": 3348}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3863

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3864

R5 — vga.drv. Addresses: `{"offset": "0x7d6", "file_offset": 3350}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3865

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3866

R5 — vga.drv. Addresses: `{"offset": "0x7da", "file_offset": 3354}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 4]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3867

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3868

R5 — vga.drv. Addresses: `{"offset": "0x7dc", "file_offset": 3356}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3869

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3870

R5 — vga.drv. Addresses: `{"offset": "0x7de", "file_offset": 3358}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3871

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3872

R5 — vga.drv. Addresses: `{"offset": "0x7e0", "file_offset": 3360}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3873

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3874

R5 — vga.drv. Addresses: `{"offset": "0x831", "file_offset": 3441}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 8]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3875

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3876

R5 — vga.drv. Addresses: `{"offset": "0x908", "file_offset": 3656}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 9]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3877

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3878

R5 — vga.drv. Addresses: `{"offset": "0x90a", "file_offset": 3658}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3879

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3880

R5 — vga.drv. Addresses: `{"offset": "0xb62", "file_offset": 4258}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 11]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3881

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3882

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 11, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3883

R5 — vga.drv. Addresses: `{"offset": "0xbf9", "file_offset": 4409}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3884

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3885

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3886

R5 — vga.drv. Addresses: `{"offset": "0xc64", "file_offset": 4516}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3887

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3888

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3889

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 13, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3890

R5 — vga.drv. Addresses: `{"offset": "0xe93", "file_offset": 5075}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 14]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3891

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3892

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3893

R5 — vga.drv. Addresses: `{"offset": "0x1151", "file_offset": 5777}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 15]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3894

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3895

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3896

R5 — vga.drv. Addresses: `{"offset": "0x13ad", "file_offset": 6381}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 16]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3897

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3898

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3899

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 16, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3900

R5 — vga.drv. Addresses: `{"offset": "0x180f", "file_offset": 7503}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 17]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3901

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 17, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3902

R5 — vga.drv. Addresses: `{"offset": "0x181b", "file_offset": 7515}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 18]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3903

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3904

R5 — vga.drv. Addresses: `{"offset": "0x1869", "file_offset": 7593}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 19]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3905

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3906

R5 — vga.drv. Addresses: `{"offset": "0x186d", "file_offset": 7597}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 20]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3907

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3908

R5 — vga.drv. Addresses: `{"offset": "0x1872", "file_offset": 7602}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 21]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3909

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3910

R5 — vga.drv. Addresses: `{"offset": "0x1874", "file_offset": 7604}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 22]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3911

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3912

R5 — vga.drv. Addresses: `{"offset": "0x18f1", "file_offset": 7729}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 23]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3913

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3914

R5 — vga.drv. Addresses: `{"offset": "0x18f3", "file_offset": 7731}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 24]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3915

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3916

R5 — vga.drv. Addresses: `{"offset": "0x18f5", "file_offset": 7733}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3917

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3918

R5 — vga.drv. Addresses: `{"offset": "0x18f7", "file_offset": 7735}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3919

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3920

R5 — vga.drv. Addresses: `{"offset": "0x196c", "file_offset": 7852}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 27]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3921

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3922

R5 — vga.drv. Addresses: `{"offset": "0x19ce", "file_offset": 7950}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 28]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3923

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3924

R5 — vga.drv. Addresses: `{"offset": "0xa4f", "file_offset": 16975}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 29]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3925

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3926

R5 — vga.drv. Addresses: `{"offset": "0xc2d", "file_offset": 17453}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 30]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3927

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3928

R5 — vga.drv. Addresses: `{"offset": "0xd1a", "file_offset": 17690}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3929

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 31, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3930

R5 — vga.drv. Addresses: `{"offset": "0xd1e", "file_offset": 17694}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3931

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 32, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3932

R5 — vga.drv. Addresses: `{"offset": "0x92a", "file_offset": 26666}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3933

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3934

R5 — vga.drv. Addresses: `{"offset": "0x92c", "file_offset": 26668}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 34]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3935

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3936

R5 — vga.drv. Addresses: `{"offset": "0x953", "file_offset": 26707}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 35]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3937

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3938

R5 — vga.drv. Addresses: `{"offset": "0x955", "file_offset": 26709}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 36]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3939

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3940

R5 — vga.drv. Addresses: `{"offset": "0x957", "file_offset": 26711}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 37]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3941

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3942

R5 — vga.drv. Addresses: `{"offset": "0x1bf", "file_offset": 29279}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 38]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3943

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3944

R5 — vga.drv. Addresses: `{"offset": "0x27b", "file_offset": 30331}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 39]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3945

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3946

R5 — vga.drv. Addresses: `{"offset": "0x27d", "file_offset": 30333}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 40]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3947

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3948

R5 — vga.drv. Addresses: `{"offset": "0x27f", "file_offset": 30335}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 41]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3949

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3950

R5 — vga.drv. Addresses: `{"offset": "0x281", "file_offset": 30337}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3951

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3952

R5 — vga.drv. Addresses: `{"offset": "0x289", "file_offset": 30345}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 43]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3953

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3954

R5 — vga.drv. Addresses: `{"offset": "0x515", "file_offset": 30997}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3955

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3956

R5 — vga.drv. Addresses: `{"offset": "0x1671", "file_offset": 37009}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3957

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3958

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 45, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3959

R5 — vga.drv. Addresses: `{"offset": "0x1682", "file_offset": 37026}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3960

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3961

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 46, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3962

R5 — vga.drv. Addresses: `{"offset": "0x99", "file_offset": 39257}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 47]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3963

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3964

R5 — vga.drv. Addresses: `{"offset": "0x9b", "file_offset": 39259}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 48]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3965

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3966

R5 — vga.drv. Addresses: `{"offset": "0x395", "file_offset": 40021}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 49]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3967

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3968

R5 — vga.drv. Addresses: `{"offset": "0x3a4", "file_offset": 40036}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 50]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3969

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3970

R5 — vga.drv. Addresses: `{"offset": "0x3a6", "file_offset": 40038}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 51]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3971

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3972

R5 — vga.drv. Addresses: `{"offset": "0x3a8", "file_offset": 40040}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3973

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3974

R5 — vga.drv. Addresses: `{"offset": "0x3d5", "file_offset": 40085}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3975

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3976

R5 — vga.drv. Addresses: `{"offset": "0x407", "file_offset": 40135}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3977

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3978

R5 — vga.drv. Addresses: `{"offset": "0x434", "file_offset": 40180}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 55]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3979

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3980

R5 — vga.drv. Addresses: `{"offset": "0x436", "file_offset": 40182}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 56]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3981

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3982

R5 — vga.drv. Addresses: `{"offset": "0x438", "file_offset": 40184}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 57]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3983

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3984

R5 — vga.drv. Addresses: `{"offset": "0x43a", "file_offset": 40186}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3985

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3986

R5 — vga.drv. Addresses: `{"offset": "0x45a", "file_offset": 40218}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 59]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3987

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3988

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 59, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3989

R5 — vga.drv. Addresses: `{"offset": "0x45c", "file_offset": 40220}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 60]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3990

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3991

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 60, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3992

R5 — vga.drv. Addresses: `{"offset": "0x45e", "file_offset": 40222}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 61]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3993

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3994

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 61, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3995

R5 — vga.drv. Addresses: `{"offset": "0x46b", "file_offset": 40235}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 62]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3996

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3997

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[0, "sites", 62, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 5459

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 20244, "old_guard_rva": 548864, "old_fallback_rva": 536576, "resume_rva": 20250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports/XADD/build.json`; JSON path `[0, "sites", 0]`.

bytes: `e9e710080090`
replacement: `f001410033c0`

## Record 5465

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[1, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5466

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[1, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5467

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[1, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5478

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[1, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5479

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[1, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5480

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[1, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5484

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1426, "entry_rva": 1426, "guard_rva": 90208, "native_rva": 90336, "fallback_rva": 90346, "native_resume_rva": 1431, "resume_rva": 1450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[3, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9605f01008945fcff15b85901003945fc75e8`
fallback_hex: `9cfab9605f01008b0189c209daf009198945fc9d3945fce9a4a4feff`
body: `pushfd;cli;mov ecx,89952;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9ada4feff`

## Record 5487

R6 through R6e; exact final scope is identified in source — WBEMCOMN.DLL. Addresses: `{"rva": 20244, "old_guard_rva": 548864, "old_fallback_rva": 536576, "resume_rva": 20250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[6, "sites", 0]`.

bytes: `e9e710080090`
replacement: `f001410033c0`

## Record 5490

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7232, "guard_rva": 52416, "native_rva": 52544, "fallback_rva": 52554, "resume_rva": 7237}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 0]`.

original_span: `8b45a80fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a80fc8e9fb4effff`

## Record 5491

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7379, "guard_rva": 52576, "native_rva": 52704, "fallback_rva": 52714, "resume_rva": 7384}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ee4effff`

## Record 5492

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7473, "guard_rva": 52912, "native_rva": 53040, "fallback_rva": 53050, "resume_rva": 7478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 2]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fc4dffff`

## Record 5493

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7545, "guard_rva": 53264, "native_rva": 53392, "fallback_rva": 53402, "resume_rva": 7550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 3]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9e44cffff`

## Record 5494

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11581, "guard_rva": 53424, "native_rva": 53552, "fallback_rva": 53562, "resume_rva": 11586}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 4]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9085cffff`

## Record 5495

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11663, "guard_rva": 53584, "native_rva": 53712, "fallback_rva": 53722, "resume_rva": 11668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 5]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9ba5bffff`

## Record 5496

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 16807, "guard_rva": 53744, "native_rva": 53872, "fallback_rva": 53882, "resume_rva": 16812}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 6]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9326fffff`

## Record 5497

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 17480, "guard_rva": 53904, "native_rva": 54032, "fallback_rva": 54042, "resume_rva": 17485}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 7]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e93371ffff`

## Record 5498

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18247, "guard_rva": 54064, "native_rva": 54192, "fallback_rva": 54202, "resume_rva": 18252}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 8]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e99273ffff`

## Record 5499

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27365, "guard_rva": 54224, "native_rva": 54352, "fallback_rva": 54362, "resume_rva": 27370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 9]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e99096ffff`

## Record 5500

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27454, "guard_rva": 54384, "native_rva": 54512, "fallback_rva": 54522, "resume_rva": 27459}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 10]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94996ffff`

## Record 5501

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27566, "guard_rva": 54544, "native_rva": 54672, "fallback_rva": 54682, "resume_rva": 27571}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 11]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e91996ffff`

## Record 5502

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27646, "guard_rva": 54704, "native_rva": 54832, "fallback_rva": 54842, "resume_rva": 27651}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9c995ffff`

## Record 5503

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27668, "guard_rva": 54864, "native_rva": 54992, "fallback_rva": 55002, "resume_rva": 27673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 13]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e93f95ffff`

## Record 5504

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28795, "guard_rva": 55024, "native_rva": 55152, "fallback_rva": 55162, "resume_rva": 28800}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90699ffff`

## Record 5505

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28811, "guard_rva": 55184, "native_rva": 55312, "fallback_rva": 55322, "resume_rva": 28816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e97698ffff`

## Record 5506

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28893, "guard_rva": 55344, "native_rva": 55472, "fallback_rva": 55482, "resume_rva": 28898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92898ffff`

## Record 5507

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28917, "guard_rva": 55504, "native_rva": 55632, "fallback_rva": 55642, "resume_rva": 28922}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[9, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9a097ffff`

## Record 5544

R6 through R6e; exact final scope is identified in source — ACPI.SYS. Addresses: `{"source_block_rva": 1426, "resume_rva": 1450, "init_rva": 83137, "original_init_rva": 75136}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[0]`.


## Record 5545

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1426, "entry_rva": 1426, "guard_rva": 90208, "native_rva": 90336, "fallback_rva": 90346, "native_resume_rva": 1431, "resume_rva": 1450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[0, "site"]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9605f01008945fcff15b85901003945fc75e8`
fallback_hex: `9cfab9605f01008b0189c209daf009198945fc9d3945fce9a4a4feff`
body: `pushfd;cli;mov ecx,89952;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9ada4feff`

## Record 5550

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7232, "guard_rva": 52416, "native_rva": 52544, "fallback_rva": 52554, "resume_rva": 7237}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 0]`.

original_span: `8b45a80fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a80fc8e9fb4effff`

## Record 5551

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7379, "guard_rva": 52576, "native_rva": 52704, "fallback_rva": 52714, "resume_rva": 7384}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ee4effff`

## Record 5552

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7473, "guard_rva": 52912, "native_rva": 53040, "fallback_rva": 53050, "resume_rva": 7478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 2]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fc4dffff`

## Record 5553

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7545, "guard_rva": 53264, "native_rva": 53392, "fallback_rva": 53402, "resume_rva": 7550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 3]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9e44cffff`

## Record 5554

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11581, "guard_rva": 53424, "native_rva": 53552, "fallback_rva": 53562, "resume_rva": 11586}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 4]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9085cffff`

## Record 5555

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11663, "guard_rva": 53584, "native_rva": 53712, "fallback_rva": 53722, "resume_rva": 11668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 5]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9ba5bffff`

## Record 5556

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 16807, "guard_rva": 53744, "native_rva": 53872, "fallback_rva": 53882, "resume_rva": 16812}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 6]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9326fffff`

## Record 5557

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 17480, "guard_rva": 53904, "native_rva": 54032, "fallback_rva": 54042, "resume_rva": 17485}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 7]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e93371ffff`

## Record 5558

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18247, "guard_rva": 54064, "native_rva": 54192, "fallback_rva": 54202, "resume_rva": 18252}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 8]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e99273ffff`

## Record 5559

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27365, "guard_rva": 54224, "native_rva": 54352, "fallback_rva": 54362, "resume_rva": 27370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 9]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e99096ffff`

## Record 5560

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27454, "guard_rva": 54384, "native_rva": 54512, "fallback_rva": 54522, "resume_rva": 27459}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 10]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94996ffff`

## Record 5561

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27566, "guard_rva": 54544, "native_rva": 54672, "fallback_rva": 54682, "resume_rva": 27571}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 11]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e91996ffff`

## Record 5562

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27646, "guard_rva": 54704, "native_rva": 54832, "fallback_rva": 54842, "resume_rva": 27651}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9c995ffff`

## Record 5563

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 27668, "guard_rva": 54864, "native_rva": 54992, "fallback_rva": 55002, "resume_rva": 27673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 13]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e93f95ffff`

## Record 5564

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28795, "guard_rva": 55024, "native_rva": 55152, "fallback_rva": 55162, "resume_rva": 28800}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90699ffff`

## Record 5565

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28811, "guard_rva": 55184, "native_rva": 55312, "fallback_rva": 55322, "resume_rva": 28816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e97698ffff`

## Record 5566

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28893, "guard_rva": 55344, "native_rva": 55472, "fallback_rva": 55482, "resume_rva": 28898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92898ffff`

## Record 5567

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 28917, "guard_rva": 55504, "native_rva": 55632, "fallback_rva": 55642, "resume_rva": 28922}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[0, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9a097ffff`

## Record 5604

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 20244, "old_guard_rva": 548864, "old_fallback_rva": 536576, "resume_rva": 20250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/xadd/build.json`; JSON path `[0, "sites", 0]`.

bytes: `e9e710080090`
replacement: `f001410033c0`

## Record 5808

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"original_entry_rva": 2629, "initializer_rva": 21504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[0]`.

bytes: `31744`

## Record 5809

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 8950, "instruction_rva": 8952}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[0, "sites", 0]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5810

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 9299, "instruction_rva": 9301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[0, "sites", 1]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5817

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 0, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5818

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 0, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5819

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 0, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5820

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 0, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5821

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 0, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 5822

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 1, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5823

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 1, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5824

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 1, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5825

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 1, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5826

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 1, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 5827

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 2, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5828

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 2, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5829

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 2, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5830

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 2, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5831

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 2, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 5832

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 3, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5833

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 3, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5834

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 3, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5835

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 3, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5836

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 3, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 5837

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 4, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5838

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 4, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5839

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 4, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5840

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 4, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5841

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 4, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 5842

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 5, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5843

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 5, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5844

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 5, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5845

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 5, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5846

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 5, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5847

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 6, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5848

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 6, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5849

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 6, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5850

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 6, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5851

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 6, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5852

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 7, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5853

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 7, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5854

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 7, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5855

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 7, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5856

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 7, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5857

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 8, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5858

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 8, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5859

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 8, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5860

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 8, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5861

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 8, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5862

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 9, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5863

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 9, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5864

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 9, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5865

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 9, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5866

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 9, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5867

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 10, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5868

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 10, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5869

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 10, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5870

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 10, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5871

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 10, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 5872

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 11, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5873

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 11, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5874

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 11, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5875

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 11, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5876

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 12, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5877

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 12, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5878

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 12, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5879

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 12, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5880

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 13, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5881

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 13, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5882

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 13, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5883

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 13, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5884

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 14, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5885

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 14, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5886

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 14, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5887

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 14, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5888

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 15, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5889

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 15, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5890

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 15, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5891

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 15, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 5892

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 16, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 5893

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 16, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 5894

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 16, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 5895

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 16, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6429

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 159, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6430

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 159, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6431

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 159, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6432

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 160, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6433

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 160, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6434

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 160, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6435

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 161, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6436

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 161, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6437

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 161, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6438

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 162, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6439

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 162, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6440

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 162, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6441

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 163, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6442

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 163, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6443

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 163, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6444

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 164, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6445

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 164, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6446

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 164, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6447

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 165, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6448

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 165, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6449

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 165, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6450

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 166, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6451

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 166, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6452

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 166, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6453

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 167, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6454

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 167, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6455

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 167, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6456

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 168, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6457

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 168, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6458

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 168, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6459

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 169, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6460

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 169, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6461

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 169, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6462

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 170, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6463

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 170, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6464

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 170, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6465

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 171, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6466

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 171, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6467

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 171, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6468

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 172, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6469

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 172, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6470

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 172, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6471

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 173, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6472

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 173, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6473

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 173, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6474

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 174, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6475

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 174, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6476

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 174, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6477

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 175, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6478

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 175, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6479

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 175, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6480

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 176, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6481

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 176, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6482

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 176, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6483

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 177, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6484

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 177, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6485

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 177, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6486

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 178, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6487

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 178, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6488

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 178, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6489

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 179, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6490

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 179, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6491

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 179, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6492

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 180, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6493

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 180, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6494

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 180, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6495

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 181, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6496

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 181, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6497

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 181, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6498

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 182, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6499

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 182, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6500

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 182, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6501

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 183, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6502

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 183, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6503

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 183, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6504

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 184, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6505

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 184, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6506

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 184, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6507

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 185, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6508

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 185, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6509

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 185, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6601

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 210, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6602

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 210, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6603

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 210, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6604

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 210, "site", "parts", 3]`.

instruction: `add edx, esi`
bytes: `03d6`

## Record 6605

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 211, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6606

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 211, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6607

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 211, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6608

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 211, "site", "parts", 3]`.

instruction: `add edx, esi`
bytes: `03d6`

## Record 6609

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 212, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6610

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 212, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6611

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 212, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6612

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 212, "site", "parts", 3]`.

instruction: `add edx, esi`
bytes: `03d6`

## Record 6613

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 213, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6614

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 213, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6615

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 213, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6616

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 213, "site", "parts", 3]`.

instruction: `add edx, esi`
bytes: `03d6`

## Record 6617

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 214, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6618

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 214, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6619

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 214, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6620

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 215, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6621

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 215, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6622

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 215, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6623

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 216, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6624

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 216, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6625

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 216, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6626

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 217, "site", "parts", 0]`.

instruction: `imul edx, edx, 0xfffff1f0`
bytes: `69d2f0f1ffff`

## Record 6627

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 217, "site", "parts", 1]`.

instruction: `add esi, edx`
bytes: `03f2`

## Record 6628

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 188196}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 217, "site", "parts", 2]`.

instruction: `imul esi`
bytes: `f7ee`

## Record 6629

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 218, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6630

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 218, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6631

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 218, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6632

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 218, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6633

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 219, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6634

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 219, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6635

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 219, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6636

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 219, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6637

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 220, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6638

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 220, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6639

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 220, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6640

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 220, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6641

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 221, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6642

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 221, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6643

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 221, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6644

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 221, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6645

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 222, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6646

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 222, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6647

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 222, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6648

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 223, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6649

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 223, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6650

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 223, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6651

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 224, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6652

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 224, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6653

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 224, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6654

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 225, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6655

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 225, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6656

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 225, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6657

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 226, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6658

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 226, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6659

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 226, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6660

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 227, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6661

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 227, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6662

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 227, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6663

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 228, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6664

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 228, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6665

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 228, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6666

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 229, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6667

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 229, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6668

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 229, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6669

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 230, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6670

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 230, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6671

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 230, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6672

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 230, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6673

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 230, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6674

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 231, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6675

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 231, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6676

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 231, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6677

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 231, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6678

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 231, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6679

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 232, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6680

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 232, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6681

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 232, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6682

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 232, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6683

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 232, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6684

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 233, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6685

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 233, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6686

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 233, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6687

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 233, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6688

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 233, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6689

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 234, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6690

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 234, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6691

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 234, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6692

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 234, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6693

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 234, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6694

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 235, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6695

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 235, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6696

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 235, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6697

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 235, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6698

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 235, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6699

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 236, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6700

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 236, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6701

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 236, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6702

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 236, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6703

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 236, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6704

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 237, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6705

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 237, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6706

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 237, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6707

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 237, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6708

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 237, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6709

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 238, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6710

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 238, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6711

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 238, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6712

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 238, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6713

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 238, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6714

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 239, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6715

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 239, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6716

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 239, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6717

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 239, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6718

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 239, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6719

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 240, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6720

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 240, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6721

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 240, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6722

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 240, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6723

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 240, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6724

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 241, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6725

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 241, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6726

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 241, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6727

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 241, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6728

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 241, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6729

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 242, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6730

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 242, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6731

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 242, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6732

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 242, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6733

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 243, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6734

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 243, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6735

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 243, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6736

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 243, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6737

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 244, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6738

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 244, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6739

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 244, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6740

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 244, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6741

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 245, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6742

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 245, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6743

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 245, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6744

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 245, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6745

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 246, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6746

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 246, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6747

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 246, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6748

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 246, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6749

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 247, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6750

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 247, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6751

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 247, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6752

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 247, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6753

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 248, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6754

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 248, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6755

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 248, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6756

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 248, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6757

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 249, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6758

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 249, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6759

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 249, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6760

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 250, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6761

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 250, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6762

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 250, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6763

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 251, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6764

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 251, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6765

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 251, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6766

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 252, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6767

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 252, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6768

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 252, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6769

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 253, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6770

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 253, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6771

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 253, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6772

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 254, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6773

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 254, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6774

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 254, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6775

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 255, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6776

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 255, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6777

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 255, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6778

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 256, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6779

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 256, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6780

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 256, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6781

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 257, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6782

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 257, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6783

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 257, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6784

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 258, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6785

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 258, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6786

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 258, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6787

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 259, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6788

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 259, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6789

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 259, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`
