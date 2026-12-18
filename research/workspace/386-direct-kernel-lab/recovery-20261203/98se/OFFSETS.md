# Windows 98 SE instruction and offset history

Each numbered entry is linked to an exact source manifest and JSON position. Records span different revisions and may overlap. They are not additive counts of original instructions. The complete bytes, original/new helper bodies, checks and hashes are in instructions-offsets.json.

## Record 2

CPUID selector v1 superseded — W98SETUP.BIN. Addresses: `{"entry_rva": 7722, "guard_rva": 29968, "native_rva": 30128, "fallback_rva": 30160, "resume_rva": 7727}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[1, "sites", 0]`.

guard_hex: `9cf606e6570274049de994009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb456661669deb5f`
native_hex: `f606e65706e977a8`

## Record 6

CPUID selector v1 superseded — SYSDM.CPL. Addresses: `{"entry_rva": 4467, "guard_rva": 45488, "native_rva": 45648, "fallback_rva": 45680, "resume_rva": 4471}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[4, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb526661669deb6c`
native_hex: `0f848060e9205f`

## Record 7

CPUID selector v1 superseded — SYSDM.CPL. Addresses: `{"entry_rva": 5438, "guard_rva": 45696, "native_rva": 45856, "fallback_rva": 45888, "resume_rva": 5442}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[4, "sites", 1]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb526661669deb6c`
native_hex: `0f84b05fe91b62`

## Record 9

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 11094, "guard_rva": 215824, "native_rva": 215952, "fallback_rva": 171272, "resume_rva": 11099}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9b851ffff`
native_hex: `f00fb10e5ee9c1dffcff`

## Record 10

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 33940, "guard_rva": 215968, "native_rva": 216096, "fallback_rva": 185440, "resume_rva": 33946}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 1]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de98088ffff`
native_hex: `f00fb1113bf0e96f38fdff`

## Record 11

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 34044, "guard_rva": 216112, "native_rva": 216240, "fallback_rva": 185472, "resume_rva": 34050}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 2]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de91088ffff`
native_hex: `f00fb1113bc7e94738fdff`

## Record 12

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 79116, "guard_rva": 216256, "native_rva": 216384, "fallback_rva": 185504, "resume_rva": 79122}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 3]`.

original_span: `f00fb1113bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9a087ffff`
native_hex: `f00fb1113bc3e9c7e7fdff`

## Record 13

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 147747, "guard_rva": 216400, "native_rva": 216528, "fallback_rva": 185536, "resume_rva": 147753}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 4]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de93087ffff`
native_hex: `f00fb1113bf0e94ef3feff`

## Record 14

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 147958, "guard_rva": 216544, "native_rva": 216672, "fallback_rva": 185568, "resume_rva": 147964}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 5]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9c086ffff`
native_hex: `f00fb1113bf8e991f3feff`

## Record 15

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148131, "guard_rva": 216688, "native_rva": 216816, "fallback_rva": 185600, "resume_rva": 148137}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 6]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de95086ffff`
native_hex: `f00fb1113bf8e9aef3feff`

## Record 16

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148229, "guard_rva": 216832, "native_rva": 216960, "fallback_rva": 185632, "resume_rva": 148235}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 7]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9e085ffff`
native_hex: `f00fb1113bf8e980f3feff`

## Record 17

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148363, "guard_rva": 216976, "native_rva": 217104, "fallback_rva": 185664, "resume_rva": 148370}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 8]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de97085ffff`
native_hex: `f00fb1113945fce976f3feff`

## Record 18

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148436, "guard_rva": 217120, "native_rva": 217248, "fallback_rva": 185696, "resume_rva": 148443}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 9]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de90085ffff`
native_hex: `f00fb1113945fce92ff3feff`

## Record 19

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148654, "guard_rva": 217264, "native_rva": 217392, "fallback_rva": 185728, "resume_rva": 148660}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 10]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de99084ffff`
native_hex: `f00fb11185c0e979f3feff`

## Record 20

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 148758, "guard_rva": 217408, "native_rva": 217536, "fallback_rva": 185760, "resume_rva": 148764}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 11]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de92084ffff`
native_hex: `f00fb1113bc7e951f3feff`

## Record 21

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 149197, "guard_rva": 217552, "native_rva": 217680, "fallback_rva": 185792, "resume_rva": 149203}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 12]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9b083ffff`
native_hex: `f00fb11185c0e978f4feff`

## Record 22

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 149467, "guard_rva": 217696, "native_rva": 217824, "fallback_rva": 185824, "resume_rva": 149474}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[0, "sites", 13]`.

original_span: `8b55f8f00fb111`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de94083ffff`
native_hex: `8b55f8f00fb111e9f6f4feff`

## Record 23

CPUID selector v1 superseded — SHLWAPI.DLL. Addresses: `{"entry_rva": 65742, "guard_rva": 278800, "native_rva": 278928, "fallback_rva": 256168, "resume_rva": 65747}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[1, "sites", 0]`.

original_span: `f00fb1115d`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de958a7ffff`
native_hex: `f00fb1115de939bffcff`

## Record 24

CPUID selector v1 superseded — MSADO15.DLL. Addresses: `{"entry_rva": 8409, "guard_rva": 352016, "native_rva": 352144, "fallback_rva": 233864, "resume_rva": 8414}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[2, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de93832feff`
native_hex: `f00fb10e5ee944c1faff`

## Record 25

CPUID selector v1 superseded — MSADCE.DLL. Addresses: `{"entry_rva": 14763, "guard_rva": 312080, "native_rva": 312208, "fallback_rva": 244116, "resume_rva": 14768}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[3, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de944f6feff`
native_hex: `f00fb10e5ee91676fbff`

## Record 26

CPUID selector v1 superseded — MSDATL2.DLL. Addresses: `{"entry_rva": 4546, "guard_rva": 71952, "native_rva": 72080, "fallback_rva": 61756, "resume_rva": 4552}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[4, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9ecd7ffff`
native_hex: `f00fb10e85c0e92df8feff`

## Record 27

CPUID selector v1 superseded — MSDATL2.DLL. Addresses: `{"entry_rva": 23737, "guard_rva": 72096, "native_rva": 72224, "fallback_rva": 61788, "resume_rva": 23743}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[4, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de97cd7ffff`
native_hex: `f00fb10e3bc2e99442ffff`

## Record 28

CPUID selector v1 superseded — OLEDB32.DLL. Addresses: `{"entry_rva": 5257, "guard_rva": 382224, "native_rva": 382352, "fallback_rva": 311616, "resume_rva": 5263}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[5, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9f0ebfeff`
native_hex: `f00fb10e85c0e9f43efaff`

## Record 29

CPUID selector v1 superseded — OLEDB32.DLL. Addresses: `{"entry_rva": 262658, "guard_rva": 382368, "native_rva": 382496, "fallback_rva": 311648, "resume_rva": 262664}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[5, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de980ebfeff`
native_hex: `f00fb10e3bc2e9dd2bfeff`

## Record 30

CPUID selector v1 superseded — SQLOLEDB.DLL. Addresses: `{"entry_rva": 7775, "guard_rva": 532752, "native_rva": 532880, "fallback_rva": 404604, "resume_rva": 7780}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[6, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de92c0bfeff`
native_hex: `f00fb10e5ee9cafcf7ff`

## Record 31

CPUID selector v1 superseded — MSXML.DLL. Addresses: `{"entry_rva": 6475, "guard_rva": 516096, "native_rva": 516224, "fallback_rva": 385136, "resume_rva": 6483}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[7, "sites", 0]`.

original_span: `8b4c24048b542408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de93000feff`
native_hex: `8b4c24048b542408e9c638f8ff`

## Record 32

CPUID selector v1 superseded — MSXML.DLL. Addresses: `{"entry_rva": 5077, "guard_rva": 516240, "native_rva": 516368, "fallback_rva": 385312, "resume_rva": 5085}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[7, "sites", 1]`.

original_span: `8b4c24048b442408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de95000feff`
native_hex: `8b4c24048b442408e9c032f8ff`

## Record 33

CPUID selector v1 superseded — MSJAVA.DLL. Addresses: `{"entry_rva": 5192, "guard_rva": 946176, "native_rva": 946304, "fallback_rva": 946331, "resume_rva": 5210}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[8, "sites", 0]`.

original_span: `8b4c24048b5424088b010fb11175fbc20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619deb5e`
native_hex: `8b4c24048b5424088b010fb1110f85f7ffffffc20800e9bfa3f1ff`

## Record 108

CPUID selector v2 — W98SETUP.BIN. Addresses: `{"entry_rva": 7722, "guard_rva": 29968, "native_rva": 30192, "fallback_rva": 30224, "resume_rva": 7727}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[1, "sites", 0]`.

guard_hex: `9cf606e6570274049de9d4009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb556661669deb6f`
native_hex: `f606e65706e937a8`

## Record 112

CPUID selector v2 — SYSDM.CPL. Addresses: `{"entry_rva": 4467, "guard_rva": 45488, "native_rva": 45712, "fallback_rva": 45744, "resume_rva": 4471}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[4, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb626661669deb7c`
native_hex: `0f844060e9e05e`

## Record 113

CPUID selector v2 — SYSDM.CPL. Addresses: `{"entry_rva": 5438, "guard_rva": 45760, "native_rva": 45984, "fallback_rva": 46016, "resume_rva": 5442}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[4, "sites", 1]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb626661669deb7c`
native_hex: `0f84305fe99b61`

## Record 115

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 11094, "guard_rva": 215824, "native_rva": 215952, "fallback_rva": 171272, "resume_rva": 11099}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99751ffff`
native_hex: `f00fb10e5ee9c1dffcff`

## Record 116

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 33940, "guard_rva": 215968, "native_rva": 216096, "fallback_rva": 185440, "resume_rva": 33946}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 1]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95f88ffff`
native_hex: `f00fb1113bf0e96f38fdff`

## Record 117

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 34044, "guard_rva": 216112, "native_rva": 216240, "fallback_rva": 185472, "resume_rva": 34050}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 2]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ef87ffff`
native_hex: `f00fb1113bc7e94738fdff`

## Record 118

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 79116, "guard_rva": 216256, "native_rva": 216384, "fallback_rva": 185504, "resume_rva": 79122}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 3]`.

original_span: `f00fb1113bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97f87ffff`
native_hex: `f00fb1113bc3e9c7e7fdff`

## Record 119

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 147747, "guard_rva": 216400, "native_rva": 216528, "fallback_rva": 185536, "resume_rva": 147753}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 4]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90f87ffff`
native_hex: `f00fb1113bf0e94ef3feff`

## Record 120

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 147958, "guard_rva": 216544, "native_rva": 216672, "fallback_rva": 185568, "resume_rva": 147964}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 5]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99f86ffff`
native_hex: `f00fb1113bf8e991f3feff`

## Record 121

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148131, "guard_rva": 216688, "native_rva": 216816, "fallback_rva": 185600, "resume_rva": 148137}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 6]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92f86ffff`
native_hex: `f00fb1113bf8e9aef3feff`

## Record 122

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148229, "guard_rva": 216832, "native_rva": 216960, "fallback_rva": 185632, "resume_rva": 148235}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 7]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bf85ffff`
native_hex: `f00fb1113bf8e980f3feff`

## Record 123

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148363, "guard_rva": 216976, "native_rva": 217104, "fallback_rva": 185664, "resume_rva": 148370}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 8]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94f85ffff`
native_hex: `f00fb1113945fce976f3feff`

## Record 124

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148436, "guard_rva": 217120, "native_rva": 217248, "fallback_rva": 185696, "resume_rva": 148443}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 9]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9df84ffff`
native_hex: `f00fb1113945fce92ff3feff`

## Record 125

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148654, "guard_rva": 217264, "native_rva": 217392, "fallback_rva": 185728, "resume_rva": 148660}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 10]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96f84ffff`
native_hex: `f00fb11185c0e979f3feff`

## Record 126

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 148758, "guard_rva": 217408, "native_rva": 217536, "fallback_rva": 185760, "resume_rva": 148764}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 11]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ff83ffff`
native_hex: `f00fb1113bc7e951f3feff`

## Record 127

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 149197, "guard_rva": 217552, "native_rva": 217680, "fallback_rva": 185792, "resume_rva": 149203}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 12]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98f83ffff`
native_hex: `f00fb11185c0e978f4feff`

## Record 128

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 149467, "guard_rva": 217696, "native_rva": 217824, "fallback_rva": 185824, "resume_rva": 149474}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[0, "sites", 13]`.

original_span: `8b55f8f00fb111`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91f83ffff`
native_hex: `8b55f8f00fb111e9f6f4feff`

## Record 129

CPUID selector v2 — SHLWAPI.DLL. Addresses: `{"entry_rva": 65742, "guard_rva": 278800, "native_rva": 278928, "fallback_rva": 256168, "resume_rva": 65747}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[1, "sites", 0]`.

original_span: `f00fb1115d`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de937a7ffff`
native_hex: `f00fb1115de939bffcff`

## Record 130

CPUID selector v2 — MSADO15.DLL. Addresses: `{"entry_rva": 8409, "guard_rva": 352016, "native_rva": 352144, "fallback_rva": 233864, "resume_rva": 8414}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[2, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91732feff`
native_hex: `f00fb10e5ee944c1faff`

## Record 131

CPUID selector v2 — MSADCE.DLL. Addresses: `{"entry_rva": 14763, "guard_rva": 312080, "native_rva": 312208, "fallback_rva": 244116, "resume_rva": 14768}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[3, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de923f6feff`
native_hex: `f00fb10e5ee91676fbff`

## Record 132

CPUID selector v2 — MSDATL2.DLL. Addresses: `{"entry_rva": 4546, "guard_rva": 71952, "native_rva": 72080, "fallback_rva": 61756, "resume_rva": 4552}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[4, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cbd7ffff`
native_hex: `f00fb10e85c0e92df8feff`

## Record 133

CPUID selector v2 — MSDATL2.DLL. Addresses: `{"entry_rva": 23737, "guard_rva": 72096, "native_rva": 72224, "fallback_rva": 61788, "resume_rva": 23743}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[4, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95bd7ffff`
native_hex: `f00fb10e3bc2e99442ffff`

## Record 134

CPUID selector v2 — OLEDB32.DLL. Addresses: `{"entry_rva": 5257, "guard_rva": 382224, "native_rva": 382352, "fallback_rva": 311616, "resume_rva": 5263}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[5, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfebfeff`
native_hex: `f00fb10e85c0e9f43efaff`

## Record 135

CPUID selector v2 — OLEDB32.DLL. Addresses: `{"entry_rva": 262658, "guard_rva": 382368, "native_rva": 382496, "fallback_rva": 311648, "resume_rva": 262664}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[5, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95febfeff`
native_hex: `f00fb10e3bc2e9dd2bfeff`

## Record 136

CPUID selector v2 — SQLOLEDB.DLL. Addresses: `{"entry_rva": 7775, "guard_rva": 532752, "native_rva": 532880, "fallback_rva": 404604, "resume_rva": 7780}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[6, "sites", 0]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90b0bfeff`
native_hex: `f00fb10e5ee9cafcf7ff`

## Record 137

CPUID selector v2 — MSXML.DLL. Addresses: `{"entry_rva": 6475, "guard_rva": 516096, "native_rva": 516224, "fallback_rva": 385136, "resume_rva": 6483}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[7, "sites", 0]`.

original_span: `8b4c24048b542408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90f00feff`
native_hex: `8b4c24048b542408e9c638f8ff`

## Record 138

CPUID selector v2 — MSXML.DLL. Addresses: `{"entry_rva": 5077, "guard_rva": 516240, "native_rva": 516368, "fallback_rva": 385312, "resume_rva": 5085}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[7, "sites", 1]`.

original_span: `8b4c24048b442408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92f00feff`
native_hex: `8b4c24048b442408e9c032f8ff`

## Record 139

CPUID selector v2 — MSJAVA.DLL. Addresses: `{"entry_rva": 5192, "guard_rva": 946176, "native_rva": 946304, "fallback_rva": 946331, "resume_rva": 5210}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[8, "sites", 0]`.

original_span: `8b4c24048b5424088b010fb11175fbc20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb3d`
native_hex: `8b4c24048b5424088b010fb1110f85f7ffffffc20800e9bfa3f1ff`

## Record 695

R2 — 1394bus.sys. Addresses: `{"entry_rva": 850, "guard_rva": 41952, "native_rva": 42080, "fallback_rva": 37328, "resume_rva": 856}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 0]`.

original_span: `0fc8834dd8ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fedffff`
native_hex: `0fc8834dd8ffe9ed5effff`

## Record 696

R2 — 1394bus.sys. Addresses: `{"entry_rva": 903, "guard_rva": 42096, "native_rva": 42224, "fallback_rva": 37360, "resume_rva": 908}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 1]`.

original_span: `0fc88b4124`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fedffff`
native_hex: `0fc88b4124e9925effff`

## Record 697

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2657, "guard_rva": 42240, "native_rva": 42368, "fallback_rva": 37392, "resume_rva": 2665}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 2]`.

original_span: `0fc88983e8140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afecffff`
native_hex: `0fc88983e8140000e9dc64ffff`

## Record 698

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2762, "guard_rva": 42384, "native_rva": 42512, "fallback_rva": 37424, "resume_rva": 2770}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 3]`.

original_span: `0fc88983ec140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fecffff`
native_hex: `0fc88983ec140000e9b564ffff`

## Record 699

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2806, "guard_rva": 42528, "native_rva": 42656, "fallback_rva": 37456, "resume_rva": 2814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 4]`.

original_span: `0fc83983e8140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfebffff`
native_hex: `0fc83983e8140000e95164ffff`

## Record 700

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2833, "guard_rva": 42672, "native_rva": 42800, "fallback_rva": 37488, "resume_rva": 2840}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 5]`.

original_span: `0fc88901830e10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95febffff`
native_hex: `0fc88901830e10e9dc63ffff`

## Record 701

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2857, "guard_rva": 42816, "native_rva": 42944, "fallback_rva": 37520, "resume_rva": 2862}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 6]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efeaffff`
native_hex: `0fc8c1e810e96463ffff`

## Record 702

R2 — 1394bus.sys. Addresses: `{"entry_rva": 2938, "guard_rva": 42960, "native_rva": 43088, "fallback_rva": 37552, "resume_rva": 2943}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 7]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97feaffff`
native_hex: `0fc88945fce92563ffff`

## Record 703

R2 — 1394bus.sys. Addresses: `{"entry_rva": 3955, "guard_rva": 43104, "native_rva": 43232, "fallback_rva": 37584, "resume_rva": 3960}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 8]`.

original_span: `0fc8894308`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90feaffff`
native_hex: `0fc8894308e98e66ffff`

## Record 704

R2 — 1394bus.sys. Addresses: `{"entry_rva": 4267, "guard_rva": 43248, "native_rva": 43376, "fallback_rva": 37616, "resume_rva": 4272}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 9]`.

original_span: `0fc889430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe9ffff`
native_hex: `0fc889430ce93667ffff`

## Record 705

R2 — 1394bus.sys. Addresses: `{"entry_rva": 5427, "guard_rva": 43392, "native_rva": 43520, "fallback_rva": 37648, "resume_rva": 5432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 10]`.

original_span: `0fc88b4e30`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe9ffff`
native_hex: `0fc88b4e30e92e6bffff`

## Record 706

R2 — 1394bus.sys. Addresses: `{"entry_rva": 5458, "guard_rva": 43536, "native_rva": 43664, "fallback_rva": 37680, "resume_rva": 5465}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 11]`.

original_span: `0fc825ffff0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe8ffff`
native_hex: `0fc825ffff0000e9bd6affff`

## Record 707

R2 — 1394bus.sys. Addresses: `{"entry_rva": 5680, "guard_rva": 43680, "native_rva": 43808, "fallback_rva": 37712, "resume_rva": 5685}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 12]`.

original_span: `0fc88b4e44`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe8ffff`
native_hex: `0fc88b4e44e90b6bffff`

## Record 708

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6743, "guard_rva": 43824, "native_rva": 43952, "fallback_rva": 37744, "resume_rva": 6748}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 13]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe7ffff`
native_hex: `0fc88945fce9a26effff`

## Record 709

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8329, "guard_rva": 43968, "native_rva": 44096, "fallback_rva": 37776, "resume_rva": 8335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 14]`.

original_span: `0fc88bc86a02`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe7ffff`
native_hex: `0fc88bc86a02e94474ffff`

## Record 710

R2 — 1394bus.sys. Addresses: `{"entry_rva": 10796, "guard_rva": 44112, "native_rva": 44240, "fallback_rva": 37808, "resume_rva": 10801}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 15]`.

original_span: `0fc88b4b50`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe6ffff`
native_hex: `0fc88b4b50e9577dffff`

## Record 711

R2 — 1394bus.sys. Addresses: `{"entry_rva": 10989, "guard_rva": 44256, "native_rva": 44384, "fallback_rva": 37840, "resume_rva": 10994}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 16]`.

original_span: `0fc88d48ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe6ffff`
native_hex: `0fc88d48ffe9887dffff`

## Record 712

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11122, "guard_rva": 44400, "native_rva": 44528, "fallback_rva": 37872, "resume_rva": 11127}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 17]`.

original_span: `0fc88a5508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe6ffff`
native_hex: `0fc88a5508e97d7dffff`

## Record 713

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11255, "guard_rva": 44544, "native_rva": 44672, "fallback_rva": 37904, "resume_rva": 11263}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 18]`.

original_span: `0fc8898574ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe5ffff`
native_hex: `0fc8898574ffffffe9727dffff`

## Record 714

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11275, "guard_rva": 44688, "native_rva": 44816, "fallback_rva": 37936, "resume_rva": 11283}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 19]`.

original_span: `0fc8898578ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe5ffff`
native_hex: `0fc8898578ffffffe9f67cffff`

## Record 715

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11295, "guard_rva": 44832, "native_rva": 44960, "fallback_rva": 37968, "resume_rva": 11303}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 20]`.

original_span: `0fc889857cffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe4ffff`
native_hex: `0fc889857cffffffe97a7cffff`

## Record 716

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11315, "guard_rva": 44976, "native_rva": 45104, "fallback_rva": 38000, "resume_rva": 11320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 21]`.

original_span: `0fc8894580`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe4ffff`
native_hex: `0fc8894580e9fe7bffff`

## Record 717

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11977, "guard_rva": 45120, "native_rva": 45248, "fallback_rva": 38032, "resume_rva": 11984}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 22]`.

original_span: `0fc88bf08975ec`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe3ffff`
native_hex: `0fc88bf08975ece9047effff`

## Record 718

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11987, "guard_rva": 45264, "native_rva": 45392, "fallback_rva": 38064, "resume_rva": 11992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 23]`.

original_span: `0fc88945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe3ffff`
native_hex: `0fc88945f0e97e7dffff`

## Record 719

R2 — 1394bus.sys. Addresses: `{"entry_rva": 11998, "guard_rva": 45408, "native_rva": 45536, "fallback_rva": 38096, "resume_rva": 12005}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 24]`.

original_span: `0fc88bc88b450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe3ffff`
native_hex: `0fc88bc88b450ce9f97cffff`

## Record 720

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12040, "guard_rva": 45552, "native_rva": 45680, "fallback_rva": 38128, "resume_rva": 12045}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 25]`.

original_span: `0fc83945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe2ffff`
native_hex: `0fc83945f0e9937cffff`

## Record 721

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12067, "guard_rva": 45696, "native_rva": 45824, "fallback_rva": 38160, "resume_rva": 12072}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 26]`.

original_span: `0fc83945f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe2ffff`
native_hex: `0fc83945f0e91e7cffff`

## Record 722

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12108, "guard_rva": 45840, "native_rva": 45968, "fallback_rva": 38192, "resume_rva": 12115}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 27]`.

original_span: `0fc88bf08b450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe1ffff`
native_hex: `0fc88bf08b450ce9b77bffff`

## Record 723

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12156, "guard_rva": 45984, "native_rva": 46112, "fallback_rva": 38224, "resume_rva": 12163}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 28]`.

original_span: `0fc88bc88b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe1ffff`
native_hex: `0fc88bc88b430ce9577bffff`

## Record 724

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12172, "guard_rva": 46128, "native_rva": 46256, "fallback_rva": 38256, "resume_rva": 12178}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 29]`.

original_span: `0fc803c18902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe0ffff`
native_hex: `0fc803c18902e9d77affff`

## Record 725

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12222, "guard_rva": 46272, "native_rva": 46400, "fallback_rva": 38288, "resume_rva": 12229}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 30]`.

original_span: `0fc88bf08b459c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe0ffff`
native_hex: `0fc88bf08b459ce9797affff`

## Record 726

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12243, "guard_rva": 46416, "native_rva": 46544, "fallback_rva": 38320, "resume_rva": 12250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 31]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffdfffff`
native_hex: `0fc88bf08b430ce9fe79ffff`

## Record 727

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12262, "guard_rva": 46560, "native_rva": 46688, "fallback_rva": 38352, "resume_rva": 12268}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 32]`.

original_span: `0fc803c68902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fdfffff`
native_hex: `0fc803c68902e98179ffff`

## Record 728

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12292, "guard_rva": 46704, "native_rva": 46832, "fallback_rva": 38384, "resume_rva": 12299}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 33]`.

original_span: `0fc88bf08b459c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fdfffff`
native_hex: `0fc88bf08b459ce90f79ffff`

## Record 729

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12313, "guard_rva": 46848, "native_rva": 46976, "fallback_rva": 38416, "resume_rva": 12320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 34]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdeffff`
native_hex: `0fc88bf08b430ce99478ffff`

## Record 730

R2 — 1394bus.sys. Addresses: `{"entry_rva": 12332, "guard_rva": 46992, "native_rva": 47120, "fallback_rva": 38448, "resume_rva": 12339}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 35]`.

original_span: `0fc803c689450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdeffff`
native_hex: `0fc803c689450ce91778ffff`

## Record 731

R2 — 1394bus.sys. Addresses: `{"entry_rva": 16490, "guard_rva": 47136, "native_rva": 47264, "fallback_rva": 38480, "resume_rva": 16496}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 36]`.

original_span: `0fc833d28bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfddffff`
native_hex: `0fc833d28bf0e9c587ffff`

## Record 732

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17089, "guard_rva": 47280, "native_rva": 47408, "fallback_rva": 38512, "resume_rva": 17096}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 37]`.

original_span: `0fc833d289450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fddffff`
native_hex: `0fc833d289450ce98c89ffff`

## Record 733

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17220, "guard_rva": 47424, "native_rva": 47552, "fallback_rva": 38544, "resume_rva": 17225}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 38]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efdcffff`
native_hex: `0fc889466ce97f89ffff`

## Record 734

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17689, "guard_rva": 47568, "native_rva": 47696, "fallback_rva": 38576, "resume_rva": 17694}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 39]`.

original_span: `0fc88b4df0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fdcffff`
native_hex: `0fc88b4df0e9c48affff`

## Record 735

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17899, "guard_rva": 47712, "native_rva": 47840, "fallback_rva": 38608, "resume_rva": 17909}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 40]`.

original_span: `0fc88bcf8986ec140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fdcffff`
native_hex: `0fc88bcf8986ec140000e9068bffff`

## Record 736

R2 — 1394bus.sys. Addresses: `{"entry_rva": 17970, "guard_rva": 47856, "native_rva": 47984, "fallback_rva": 38640, "resume_rva": 17978}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 41]`.

original_span: `0fc88986ec140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdbffff`
native_hex: `0fc88986ec140000e9bd8affff`

## Record 737

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18153, "guard_rva": 48000, "native_rva": 48128, "fallback_rva": 38672, "resume_rva": 18161}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 42]`.

original_span: `0fc88986f0140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdbffff`
native_hex: `0fc88986f0140000e9e48affff`

## Record 738

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18231, "guard_rva": 48144, "native_rva": 48272, "fallback_rva": 38704, "resume_rva": 18239}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 43]`.

original_span: `0fc88986f0140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdaffff`
native_hex: `0fc88986f0140000e9a28affff`

## Record 739

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18303, "guard_rva": 48288, "native_rva": 48416, "fallback_rva": 38736, "resume_rva": 18311}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 44]`.

original_span: `0fc88981ec140000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdaffff`
native_hex: `0fc88981ec140000e95a8affff`

## Record 740

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22801, "guard_rva": 48432, "native_rva": 48560, "fallback_rva": 38768, "resume_rva": 22806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 45]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd9ffff`
native_hex: `0fc8894508e95c9bffff`

## Record 741

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22827, "guard_rva": 48576, "native_rva": 48704, "fallback_rva": 38800, "resume_rva": 22832}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 46]`.

original_span: `0fc88b550c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd9ffff`
native_hex: `0fc88b550ce9e69affff`

## Record 742

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23784, "guard_rva": 48720, "native_rva": 48848, "fallback_rva": 38832, "resume_rva": 23789}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 47]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd8ffff`
native_hex: `0fc8894508e9139effff`

## Record 743

R2 — 1394bus.sys. Addresses: `{"entry_rva": 23839, "guard_rva": 48864, "native_rva": 48992, "fallback_rva": 38864, "resume_rva": 23844}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 48]`.

original_span: `0fc88d4de4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd8ffff`
native_hex: `0fc88d4de4e9ba9dffff`

## Record 744

R2 — 1394bus.sys. Addresses: `{"entry_rva": 24422, "guard_rva": 49008, "native_rva": 49136, "fallback_rva": 38896, "resume_rva": 24427}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 49]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd8ffff`
native_hex: `0fc8894508e9719fffff`

## Record 745

R2 — 1394bus.sys. Addresses: `{"entry_rva": 24477, "guard_rva": 49152, "native_rva": 49280, "fallback_rva": 38928, "resume_rva": 24482}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 50]`.

original_span: `0fc88d4de4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd7ffff`
native_hex: `0fc88d4de4e9189fffff`

## Record 746

R2 — 1394bus.sys. Addresses: `{"entry_rva": 24802, "guard_rva": 49296, "native_rva": 49424, "fallback_rva": 38960, "resume_rva": 24809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 51]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd7ffff`
native_hex: `0fc8a900000080e9cd9fffff`

## Record 747

R2 — 1394bus.sys. Addresses: `{"entry_rva": 24959, "guard_rva": 49440, "native_rva": 49568, "fallback_rva": 38992, "resume_rva": 24966}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 52]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd6ffff`
native_hex: `0fc8a900000080e9da9fffff`

## Record 748

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25362, "guard_rva": 49584, "native_rva": 49712, "fallback_rva": 39024, "resume_rva": 25369}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 53]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd6ffff`
native_hex: `0fc8a900000080e9dda0ffff`

## Record 749

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25854, "guard_rva": 49728, "native_rva": 49856, "fallback_rva": 39056, "resume_rva": 25859}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 54]`.

original_span: `0fc88b5154`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd5ffff`
native_hex: `0fc88b5154e939a2ffff`

## Record 750

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25957, "guard_rva": 49872, "native_rva": 50000, "fallback_rva": 39088, "resume_rva": 25962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 55]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd5ffff`
native_hex: `0fc88945f8e910a2ffff`

## Record 751

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26282, "guard_rva": 50016, "native_rva": 50144, "fallback_rva": 39120, "resume_rva": 26287}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 56]`.

original_span: `0fc88b4dd8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd5ffff`
native_hex: `0fc88b4dd8e9c5a2ffff`

## Record 752

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26358, "guard_rva": 50160, "native_rva": 50288, "fallback_rva": 39152, "resume_rva": 26363}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 57]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd4ffff`
native_hex: `0fc88945f8e981a2ffff`

## Record 753

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26742, "guard_rva": 50304, "native_rva": 50432, "fallback_rva": 39184, "resume_rva": 26747}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 58]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd4ffff`
native_hex: `0fc8c1e002e971a3ffff`

## Record 754

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26783, "guard_rva": 50448, "native_rva": 50576, "fallback_rva": 39216, "resume_rva": 26788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 59]`.

original_span: `0fc88b4e54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd3ffff`
native_hex: `0fc88b4e54e90aa3ffff`

## Record 755

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26844, "guard_rva": 50592, "native_rva": 50720, "fallback_rva": 39248, "resume_rva": 26849}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 60]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd3ffff`
native_hex: `0fc88945f8e9b7a2ffff`

## Record 756

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27094, "guard_rva": 50736, "native_rva": 50864, "fallback_rva": 39280, "resume_rva": 27099}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 61]`.

original_span: `0fc88b4e54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd2ffff`
native_hex: `0fc88b4e54e921a3ffff`

## Record 757

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27125, "guard_rva": 50880, "native_rva": 51008, "fallback_rva": 39312, "resume_rva": 27130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 62]`.

original_span: `0fc88b55ec`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd2ffff`
native_hex: `0fc88b55ece9b0a2ffff`

## Record 758

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27160, "guard_rva": 51024, "native_rva": 51152, "fallback_rva": 39344, "resume_rva": 27165}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 63]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd1ffff`
native_hex: `0fc8c1e002e943a2ffff`

## Record 759

R2 — 1394bus.sys. Addresses: `{"entry_rva": 27220, "guard_rva": 51168, "native_rva": 51296, "fallback_rva": 39376, "resume_rva": 27225}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 64]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd1ffff`
native_hex: `0fc88945f8e9efa1ffff`

## Record 760

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28589, "guard_rva": 51312, "native_rva": 51440, "fallback_rva": 39408, "resume_rva": 28597}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 65]`.

original_span: `0fc88b1d704e0100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd1ffff`
native_hex: `0fc88b1d704e0100e9b8a6ffff`

## Record 761

R2 — 1394bus.sys. Addresses: `{"entry_rva": 28887, "guard_rva": 51456, "native_rva": 51584, "fallback_rva": 39440, "resume_rva": 28892}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 66]`.

original_span: `0fc8394604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd0ffff`
native_hex: `0fc8394604e952a7ffff`

## Record 762

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29163, "guard_rva": 51600, "native_rva": 51728, "fallback_rva": 39472, "resume_rva": 29170}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 67]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd0ffff`
native_hex: `0fc8890183c104e9d6a7ffff`

## Record 763

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29187, "guard_rva": 51744, "native_rva": 51872, "fallback_rva": 39504, "resume_rva": 29194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 68]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfcfffff`
native_hex: `0fc8890183c104e95ea7ffff`

## Record 764

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29231, "guard_rva": 51888, "native_rva": 52016, "fallback_rva": 39536, "resume_rva": 29236}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 69]`.

original_span: `0fc88b5750`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fcfffff`
native_hex: `0fc88b5750e9faa6ffff`

## Record 765

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29262, "guard_rva": 52032, "native_rva": 52160, "fallback_rva": 39568, "resume_rva": 29267}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 70]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efceffff`
native_hex: `0fc88945fce989a6ffff`

## Record 766

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29288, "guard_rva": 52176, "native_rva": 52304, "fallback_rva": 39600, "resume_rva": 29293}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 71]`.

original_span: `0fc8894660`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fceffff`
native_hex: `0fc8894660e913a6ffff`

## Record 767

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29302, "guard_rva": 52320, "native_rva": 52448, "fallback_rva": 39632, "resume_rva": 29307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 72]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fceffff`
native_hex: `0fc88945fce991a5ffff`

## Record 768

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29328, "guard_rva": 52464, "native_rva": 52592, "fallback_rva": 39664, "resume_rva": 29333}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 73]`.

original_span: `0fc889463c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcdffff`
native_hex: `0fc889463ce91ba5ffff`

## Record 769

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29342, "guard_rva": 52608, "native_rva": 52736, "fallback_rva": 39696, "resume_rva": 29347}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 74]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fcdffff`
native_hex: `0fc88945fce999a4ffff`

## Record 770

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29368, "guard_rva": 52752, "native_rva": 52880, "fallback_rva": 39728, "resume_rva": 29373}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 75]`.

original_span: `0fc8894628`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfccffff`
native_hex: `0fc8894628e923a4ffff`

## Record 771

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29382, "guard_rva": 52896, "native_rva": 53024, "fallback_rva": 39760, "resume_rva": 29387}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 76]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fccffff`
native_hex: `0fc88945fce9a1a3ffff`

## Record 772

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29408, "guard_rva": 53040, "native_rva": 53168, "fallback_rva": 39792, "resume_rva": 29413}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 77]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfcbffff`
native_hex: `0fc8894614e92ba3ffff`

## Record 773

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29427, "guard_rva": 53184, "native_rva": 53312, "fallback_rva": 39824, "resume_rva": 29432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 78]`.

original_span: `0fc88b4f48`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fcbffff`
native_hex: `0fc88b4f48e9aea2ffff`

## Record 774

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29636, "guard_rva": 53328, "native_rva": 53456, "fallback_rva": 39856, "resume_rva": 29643}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 79]`.

original_span: `0fc86831333934`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffcaffff`
native_hex: `0fc86831333934e9efa2ffff`

## Record 775

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30687, "guard_rva": 53472, "native_rva": 53600, "fallback_rva": 39888, "resume_rva": 30695}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 80]`.

original_span: `0fc8898770030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fcaffff`
native_hex: `0fc8898770030000e97aa6ffff`

## Record 776

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30707, "guard_rva": 53616, "native_rva": 53744, "fallback_rva": 39920, "resume_rva": 30712}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 81]`.

original_span: `0fc88b750c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fcaffff`
native_hex: `0fc88b750ce9fea5ffff`

## Record 777

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31095, "guard_rva": 53760, "native_rva": 53888, "fallback_rva": 39952, "resume_rva": 31103}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 82]`.

original_span: `0fc88d8f74030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afc9ffff`
native_hex: `0fc88d8f74030000e9f2a6ffff`

## Record 778

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31184, "guard_rva": 53904, "native_rva": 54032, "fallback_rva": 39984, "resume_rva": 31189}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 83]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fc9ffff`
native_hex: `0fc88b4d14e9bba6ffff`

## Record 779

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31390, "guard_rva": 54048, "native_rva": 54176, "fallback_rva": 40016, "resume_rva": 31395}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 84]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfc8ffff`
native_hex: `0fc8894664e9f9a6ffff`

## Record 780

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31406, "guard_rva": 54192, "native_rva": 54320, "fallback_rva": 40048, "resume_rva": 31411}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 85]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fc8ffff`
native_hex: `0fc889466ce979a6ffff`

## Record 781

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31437, "guard_rva": 54336, "native_rva": 54464, "fallback_rva": 40080, "resume_rva": 31442}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 86]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efc7ffff`
native_hex: `0fc8894664e908a6ffff`

## Record 782

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31450, "guard_rva": 54480, "native_rva": 54608, "fallback_rva": 40112, "resume_rva": 31455}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 87]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fc7ffff`
native_hex: `0fc889466ce985a5ffff`

## Record 783

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31503, "guard_rva": 54624, "native_rva": 54752, "fallback_rva": 40144, "resume_rva": 31508}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 88]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fc7ffff`
native_hex: `0fc88b4d14e92aa5ffff`

## Record 784

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31827, "guard_rva": 54768, "native_rva": 54896, "fallback_rva": 40176, "resume_rva": 31832}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 89]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fc6ffff`
native_hex: `0fc8894664e9dea5ffff`

## Record 785

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31843, "guard_rva": 54912, "native_rva": 55040, "fallback_rva": 40208, "resume_rva": 31849}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 90]`.

original_span: `0fc8837d0c1f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fc6ffff`
native_hex: `0fc8837d0c1fe95ea5ffff`

## Record 786

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31874, "guard_rva": 55056, "native_rva": 55184, "fallback_rva": 40240, "resume_rva": 31879}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 91]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfc5ffff`
native_hex: `0fc8894664e9eda4ffff`

## Record 787

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31887, "guard_rva": 55200, "native_rva": 55328, "fallback_rva": 40272, "resume_rva": 31892}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 92]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fc5ffff`
native_hex: `0fc889466ce96aa4ffff`

## Record 788

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31948, "guard_rva": 55344, "native_rva": 55472, "fallback_rva": 40304, "resume_rva": 31953}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 93]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfc4ffff`
native_hex: `0fc88b4d14e917a4ffff`

## Record 789

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32516, "guard_rva": 55488, "native_rva": 55616, "fallback_rva": 40336, "resume_rva": 32521}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 94]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fc4ffff`
native_hex: `0fc88b4dfce9bfa5ffff`

## Record 790

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32595, "guard_rva": 55632, "native_rva": 55760, "fallback_rva": 40368, "resume_rva": 32601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 95]`.

original_span: `0fc85689466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffc3ffff`
native_hex: `0fc85689466ce97ea5ffff`

## Record 791

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33121, "guard_rva": 55776, "native_rva": 55904, "fallback_rva": 40400, "resume_rva": 33129}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 96]`.

original_span: `0fc88d9f70030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fc3ffff`
native_hex: `0fc88d9f70030000e9fca6ffff`

## Record 792

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33143, "guard_rva": 55920, "native_rva": 56048, "fallback_rva": 40432, "resume_rva": 33151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 97]`.

original_span: `0fc8898774030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fc3ffff`
native_hex: `0fc8898774030000e982a6ffff`

## Record 793

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33752, "guard_rva": 56064, "native_rva": 56192, "fallback_rva": 40464, "resume_rva": 33760}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 98]`.

original_span: `0fc88d8f70030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afc2ffff`
native_hex: `0fc88d8f70030000e953a8ffff`

## Record 794

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33774, "guard_rva": 56208, "native_rva": 56336, "fallback_rva": 40496, "resume_rva": 33782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 99]`.

original_span: `0fc8898774030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fc2ffff`
native_hex: `0fc8898774030000e9d9a7ffff`

## Record 795

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33805, "guard_rva": 56352, "native_rva": 56480, "fallback_rva": 40528, "resume_rva": 33815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 100]`.

original_span: `0fc833d289876c030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfc1ffff`
native_hex: `0fc833d289876c030000e968a7ffff`

## Record 796

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33978, "guard_rva": 56496, "native_rva": 56624, "fallback_rva": 40560, "resume_rva": 33985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 101]`.

original_span: `0fc833d28b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fc1ffff`
native_hex: `0fc833d28b4d14e985a7ffff`

## Record 797

R2 — 1394bus.sys. Addresses: `{"entry_rva": 34200, "guard_rva": 56640, "native_rva": 56768, "fallback_rva": 40592, "resume_rva": 34205}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 102]`.

original_span: `0fc88b550c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efc0ffff`
native_hex: `0fc88b550ce9d3a7ffff`

## Record 798

R2 — 1394bus.sys. Addresses: `{"entry_rva": 34216, "guard_rva": 56784, "native_rva": 56912, "fallback_rva": 40624, "resume_rva": 34223}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 103]`.

original_span: `0fc88901897a54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fc0ffff`
native_hex: `0fc88901897a54e953a7ffff`

## Record 799

R2 — 1394bus.sys. Addresses: `{"entry_rva": 34666, "guard_rva": 56928, "native_rva": 57056, "fallback_rva": 40656, "resume_rva": 34674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 104]`.

original_span: `0fc88d8f6c030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fc0ffff`
native_hex: `0fc88d8f6c030000e985a8ffff`

## Record 800

R2 — 1394bus.sys. Addresses: `{"entry_rva": 34782, "guard_rva": 57072, "native_rva": 57200, "fallback_rva": 40688, "resume_rva": 34787}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "sites", 105]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fbfffff`
native_hex: `0fc889466ce969a8ffff`

## Record 801

R2 — 1394bus.sys. Addresses: `{"rva": 850}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 0]`.

original_span: `0fc8834dd8ff`
fallback_hex: `9c86e0c1c01086e09d834dd8ffe97671ffff`

## Record 802

R2 — 1394bus.sys. Addresses: `{"rva": 903}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 1]`.

original_span: `0fc88b4124`
fallback_hex: `9c86e0c1c01086e09d8b4124e98b71ffff`

## Record 803

R2 — 1394bus.sys. Addresses: `{"rva": 2657}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 2]`.

original_span: `0fc88983e8140000`
fallback_hex: `9c86e0c1c01086e09d8983e8140000e94578ffff`

## Record 804

R2 — 1394bus.sys. Addresses: `{"rva": 2762}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 3]`.

original_span: `0fc88983ec140000`
fallback_hex: `9c86e0c1c01086e09d8983ec140000e98e78ffff`

## Record 805

R2 — 1394bus.sys. Addresses: `{"rva": 2806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 4]`.

original_span: `0fc83983e8140000`
fallback_hex: `9c86e0c1c01086e09d3983e8140000e99a78ffff`

## Record 806

R2 — 1394bus.sys. Addresses: `{"rva": 2833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 5]`.

original_span: `0fc88901830e10`
fallback_hex: `9c86e0c1c01086e09d8901830e10e99578ffff`

## Record 807

R2 — 1394bus.sys. Addresses: `{"rva": 2857}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 6]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e98d78ffff`

## Record 808

R2 — 1394bus.sys. Addresses: `{"rva": 2938}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 7]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9be78ffff`

## Record 809

R2 — 1394bus.sys. Addresses: `{"rva": 3955}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 8]`.

original_span: `0fc8894308`
fallback_hex: `9c86e0c1c01086e09d894308e9977cffff`

## Record 810

R2 — 1394bus.sys. Addresses: `{"rva": 4267}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 9]`.

original_span: `0fc889430c`
fallback_hex: `9c86e0c1c01086e09d89430ce9af7dffff`

## Record 811

R2 — 1394bus.sys. Addresses: `{"rva": 5427}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 10]`.

original_span: `0fc88b4e30`
fallback_hex: `9c86e0c1c01086e09d8b4e30e91782ffff`

## Record 812

R2 — 1394bus.sys. Addresses: `{"rva": 5458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 11]`.

original_span: `0fc825ffff0000`
fallback_hex: `9c86e0c1c01086e09d25ffff0000e91682ffff`

## Record 813

R2 — 1394bus.sys. Addresses: `{"rva": 5680}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 12]`.

original_span: `0fc88b4e44`
fallback_hex: `9c86e0c1c01086e09d8b4e44e9d482ffff`

## Record 814

R2 — 1394bus.sys. Addresses: `{"rva": 6743}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 13]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9db86ffff`

## Record 815

R2 — 1394bus.sys. Addresses: `{"rva": 8329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 14]`.

original_span: `0fc88bc86a02`
fallback_hex: `9c86e0c1c01086e09d8bc86a02e9ed8cffff`

## Record 816

R2 — 1394bus.sys. Addresses: `{"rva": 10796}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 15]`.

original_span: `0fc88b4b50`
fallback_hex: `9c86e0c1c01086e09d8b4b50e97096ffff`

## Record 817

R2 — 1394bus.sys. Addresses: `{"rva": 10989}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 16]`.

original_span: `0fc88d48ff`
fallback_hex: `9c86e0c1c01086e09d8d48ffe91197ffff`

## Record 818

R2 — 1394bus.sys. Addresses: `{"rva": 11122}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 17]`.

original_span: `0fc88a5508`
fallback_hex: `9c86e0c1c01086e09d8a5508e97697ffff`

## Record 819

R2 — 1394bus.sys. Addresses: `{"rva": 11255}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 18]`.

original_span: `0fc8898574ffffff`
fallback_hex: `9c86e0c1c01086e09d898574ffffffe9db97ffff`

## Record 820

R2 — 1394bus.sys. Addresses: `{"rva": 11275}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 19]`.

original_span: `0fc8898578ffffff`
fallback_hex: `9c86e0c1c01086e09d898578ffffffe9cf97ffff`

## Record 821

R2 — 1394bus.sys. Addresses: `{"rva": 11295}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 20]`.

original_span: `0fc889857cffffff`
fallback_hex: `9c86e0c1c01086e09d89857cffffffe9c397ffff`

## Record 822

R2 — 1394bus.sys. Addresses: `{"rva": 11315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 21]`.

original_span: `0fc8894580`
fallback_hex: `9c86e0c1c01086e09d894580e9b797ffff`

## Record 823

R2 — 1394bus.sys. Addresses: `{"rva": 11977}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 22]`.

original_span: `0fc88bf08975ec`
fallback_hex: `9c86e0c1c01086e09d8bf08975ece92d9affff`

## Record 824

R2 — 1394bus.sys. Addresses: `{"rva": 11987}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 23]`.

original_span: `0fc88945f0`
fallback_hex: `9c86e0c1c01086e09d8945f0e9179affff`

## Record 825

R2 — 1394bus.sys. Addresses: `{"rva": 11998}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 24]`.

original_span: `0fc88bc88b450c`
fallback_hex: `9c86e0c1c01086e09d8bc88b450ce9029affff`

## Record 826

R2 — 1394bus.sys. Addresses: `{"rva": 12040}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 25]`.

original_span: `0fc83945f0`
fallback_hex: `9c86e0c1c01086e09d3945f0e90c9affff`

## Record 827

R2 — 1394bus.sys. Addresses: `{"rva": 12067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 26]`.

original_span: `0fc83945f0`
fallback_hex: `9c86e0c1c01086e09d3945f0e9079affff`

## Record 828

R2 — 1394bus.sys. Addresses: `{"rva": 12108}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 27]`.

original_span: `0fc88bf08b450c`
fallback_hex: `9c86e0c1c01086e09d8bf08b450ce9109affff`

## Record 829

R2 — 1394bus.sys. Addresses: `{"rva": 12156}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 28]`.

original_span: `0fc88bc88b430c`
fallback_hex: `9c86e0c1c01086e09d8bc88b430ce9209affff`

## Record 830

R2 — 1394bus.sys. Addresses: `{"rva": 12172}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 29]`.

original_span: `0fc803c18902`
fallback_hex: `9c86e0c1c01086e09d03c18902e9109affff`

## Record 831

R2 — 1394bus.sys. Addresses: `{"rva": 12222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 30]`.

original_span: `0fc88bf08b459c`
fallback_hex: `9c86e0c1c01086e09d8bf08b459ce9229affff`

## Record 832

R2 — 1394bus.sys. Addresses: `{"rva": 12243}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 31]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce9179affff`

## Record 833

R2 — 1394bus.sys. Addresses: `{"rva": 12262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 32]`.

original_span: `0fc803c68902`
fallback_hex: `9c86e0c1c01086e09d03c68902e90a9affff`

## Record 834

R2 — 1394bus.sys. Addresses: `{"rva": 12292}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 33]`.

original_span: `0fc88bf08b459c`
fallback_hex: `9c86e0c1c01086e09d8bf08b459ce9089affff`

## Record 835

R2 — 1394bus.sys. Addresses: `{"rva": 12313}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 34]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce9fd99ffff`

## Record 836

R2 — 1394bus.sys. Addresses: `{"rva": 12332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 35]`.

original_span: `0fc803c689450c`
fallback_hex: `9c86e0c1c01086e09d03c689450ce9f099ffff`

## Record 837

R2 — 1394bus.sys. Addresses: `{"rva": 16490}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 36]`.

original_span: `0fc833d28bf0`
fallback_hex: `9c86e0c1c01086e09d33d28bf0e90eaaffff`

## Record 838

R2 — 1394bus.sys. Addresses: `{"rva": 17089}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 37]`.

original_span: `0fc833d289450c`
fallback_hex: `9c86e0c1c01086e09d33d289450ce945acffff`

## Record 839

R2 — 1394bus.sys. Addresses: `{"rva": 17220}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 38]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce9a8acffff`

## Record 840

R2 — 1394bus.sys. Addresses: `{"rva": 17689}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 39]`.

original_span: `0fc88b4df0`
fallback_hex: `9c86e0c1c01086e09d8b4df0e95daeffff`

## Record 841

R2 — 1394bus.sys. Addresses: `{"rva": 17899}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 40]`.

original_span: `0fc88bcf8986ec140000`
fallback_hex: `9c86e0c1c01086e09d8bcf8986ec140000e90fafffff`

## Record 842

R2 — 1394bus.sys. Addresses: `{"rva": 17970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 41]`.

original_span: `0fc88986ec140000`
fallback_hex: `9c86e0c1c01086e09d8986ec140000e936afffff`

## Record 843

R2 — 1394bus.sys. Addresses: `{"rva": 18153}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 42]`.

original_span: `0fc88986f0140000`
fallback_hex: `9c86e0c1c01086e09d8986f0140000e9cdafffff`

## Record 844

R2 — 1394bus.sys. Addresses: `{"rva": 18231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 43]`.

original_span: `0fc88986f0140000`
fallback_hex: `9c86e0c1c01086e09d8986f0140000e9fbafffff`

## Record 845

R2 — 1394bus.sys. Addresses: `{"rva": 18303}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 44]`.

original_span: `0fc88981ec140000`
fallback_hex: `9c86e0c1c01086e09d8981ec140000e923b0ffff`

## Record 846

R2 — 1394bus.sys. Addresses: `{"rva": 22801}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 45]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e995c1ffff`

## Record 847

R2 — 1394bus.sys. Addresses: `{"rva": 22827}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 46]`.

original_span: `0fc88b550c`
fallback_hex: `9c86e0c1c01086e09d8b550ce98fc1ffff`

## Record 848

R2 — 1394bus.sys. Addresses: `{"rva": 23784}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 47]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e92cc5ffff`

## Record 849

R2 — 1394bus.sys. Addresses: `{"rva": 23839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 48]`.

original_span: `0fc88d4de4`
fallback_hex: `9c86e0c1c01086e09d8d4de4e943c5ffff`

## Record 850

R2 — 1394bus.sys. Addresses: `{"rva": 24422}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 49]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e96ac7ffff`

## Record 851

R2 — 1394bus.sys. Addresses: `{"rva": 24477}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 50]`.

original_span: `0fc88d4de4`
fallback_hex: `9c86e0c1c01086e09d8d4de4e981c7ffff`

## Record 852

R2 — 1394bus.sys. Addresses: `{"rva": 24802}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 51]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9a6c8ffff`

## Record 853

R2 — 1394bus.sys. Addresses: `{"rva": 24959}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 52]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e923c9ffff`

## Record 854

R2 — 1394bus.sys. Addresses: `{"rva": 25362}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 53]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e996caffff`

## Record 855

R2 — 1394bus.sys. Addresses: `{"rva": 25854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 54]`.

original_span: `0fc88b5154`
fallback_hex: `9c86e0c1c01086e09d8b5154e962ccffff`

## Record 856

R2 — 1394bus.sys. Addresses: `{"rva": 25957}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 55]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e9a9ccffff`

## Record 857

R2 — 1394bus.sys. Addresses: `{"rva": 26282}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 56]`.

original_span: `0fc88b4dd8`
fallback_hex: `9c86e0c1c01086e09d8b4dd8e9cecdffff`

## Record 858

R2 — 1394bus.sys. Addresses: `{"rva": 26358}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 57]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e9facdffff`

## Record 859

R2 — 1394bus.sys. Addresses: `{"rva": 26742}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 58]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e95acfffff`

## Record 860

R2 — 1394bus.sys. Addresses: `{"rva": 26783}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 59]`.

original_span: `0fc88b4e54`
fallback_hex: `9c86e0c1c01086e09d8b4e54e963cfffff`

## Record 861

R2 — 1394bus.sys. Addresses: `{"rva": 26844}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 60]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e980cfffff`

## Record 862

R2 — 1394bus.sys. Addresses: `{"rva": 27094}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 61]`.

original_span: `0fc88b4e54`
fallback_hex: `9c86e0c1c01086e09d8b4e54e95ad0ffff`

## Record 863

R2 — 1394bus.sys. Addresses: `{"rva": 27125}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 62]`.

original_span: `0fc88b55ec`
fallback_hex: `9c86e0c1c01086e09d8b55ece959d0ffff`

## Record 864

R2 — 1394bus.sys. Addresses: `{"rva": 27160}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 63]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e95cd0ffff`

## Record 865

R2 — 1394bus.sys. Addresses: `{"rva": 27220}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 64]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e978d0ffff`

## Record 866

R2 — 1394bus.sys. Addresses: `{"rva": 28589}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 65]`.

original_span: `0fc88b1d704e0100`
fallback_hex: `9c86e0c1c01086e09d8b1d704e0100e9b1d5ffff`

## Record 867

R2 — 1394bus.sys. Addresses: `{"rva": 28887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 66]`.

original_span: `0fc8394604`
fallback_hex: `9c86e0c1c01086e09d394604e9bbd6ffff`

## Record 868

R2 — 1394bus.sys. Addresses: `{"rva": 29163}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 67]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e9afd7ffff`

## Record 869

R2 — 1394bus.sys. Addresses: `{"rva": 29187}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 68]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e9a7d7ffff`

## Record 870

R2 — 1394bus.sys. Addresses: `{"rva": 29231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 69]`.

original_span: `0fc88b5750`
fallback_hex: `9c86e0c1c01086e09d8b5750e9b3d7ffff`

## Record 871

R2 — 1394bus.sys. Addresses: `{"rva": 29262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 70]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce9b2d7ffff`

## Record 872

R2 — 1394bus.sys. Addresses: `{"rva": 29288}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 71]`.

original_span: `0fc8894660`
fallback_hex: `9c86e0c1c01086e09d894660e9acd7ffff`

## Record 873

R2 — 1394bus.sys. Addresses: `{"rva": 29302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 72]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce99ad7ffff`

## Record 874

R2 — 1394bus.sys. Addresses: `{"rva": 29328}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 73]`.

original_span: `0fc889463c`
fallback_hex: `9c86e0c1c01086e09d89463ce994d7ffff`

## Record 875

R2 — 1394bus.sys. Addresses: `{"rva": 29342}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 74]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce982d7ffff`

## Record 876

R2 — 1394bus.sys. Addresses: `{"rva": 29368}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 75]`.

original_span: `0fc8894628`
fallback_hex: `9c86e0c1c01086e09d894628e97cd7ffff`

## Record 877

R2 — 1394bus.sys. Addresses: `{"rva": 29382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 76]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce96ad7ffff`

## Record 878

R2 — 1394bus.sys. Addresses: `{"rva": 29408}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 77]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e964d7ffff`

## Record 879

R2 — 1394bus.sys. Addresses: `{"rva": 29427}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 78]`.

original_span: `0fc88b4f48`
fallback_hex: `9c86e0c1c01086e09d8b4f48e957d7ffff`

## Record 880

R2 — 1394bus.sys. Addresses: `{"rva": 29636}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 79]`.

original_span: `0fc86831333934`
fallback_hex: `9c86e0c1c01086e09d6831333934e908d8ffff`

## Record 881

R2 — 1394bus.sys. Addresses: `{"rva": 30687}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 80]`.

original_span: `0fc8898770030000`
fallback_hex: `9c86e0c1c01086e09d898770030000e903dcffff`

## Record 882

R2 — 1394bus.sys. Addresses: `{"rva": 30707}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 81]`.

original_span: `0fc88b750c`
fallback_hex: `9c86e0c1c01086e09d8b750ce9f7dbffff`

## Record 883

R2 — 1394bus.sys. Addresses: `{"rva": 31095}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 82]`.

original_span: `0fc88d8f74030000`
fallback_hex: `9c86e0c1c01086e09d8d8f74030000e95bddffff`

## Record 884

R2 — 1394bus.sys. Addresses: `{"rva": 31184}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 83]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e994ddffff`

## Record 885

R2 — 1394bus.sys. Addresses: `{"rva": 31390}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 84]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e942deffff`

## Record 886

R2 — 1394bus.sys. Addresses: `{"rva": 31406}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 85]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce932deffff`

## Record 887

R2 — 1394bus.sys. Addresses: `{"rva": 31437}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 86]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e931deffff`

## Record 888

R2 — 1394bus.sys. Addresses: `{"rva": 31450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 87]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce91edeffff`

## Record 889

R2 — 1394bus.sys. Addresses: `{"rva": 31503}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 88]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e933deffff`

## Record 890

R2 — 1394bus.sys. Addresses: `{"rva": 31827}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 89]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e957dfffff`

## Record 891

R2 — 1394bus.sys. Addresses: `{"rva": 31843}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 90]`.

original_span: `0fc8837d0c1f`
fallback_hex: `9c86e0c1c01086e09d837d0c1fe947dfffff`

## Record 892

R2 — 1394bus.sys. Addresses: `{"rva": 31874}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 91]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e946dfffff`

## Record 893

R2 — 1394bus.sys. Addresses: `{"rva": 31887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 92]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce933dfffff`

## Record 894

R2 — 1394bus.sys. Addresses: `{"rva": 31948}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 93]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e950dfffff`

## Record 895

R2 — 1394bus.sys. Addresses: `{"rva": 32516}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 94]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce968e1ffff`

## Record 896

R2 — 1394bus.sys. Addresses: `{"rva": 32595}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 95]`.

original_span: `0fc85689466c`
fallback_hex: `9c86e0c1c01086e09d5689466ce997e1ffff`

## Record 897

R2 — 1394bus.sys. Addresses: `{"rva": 33121}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 96]`.

original_span: `0fc88d9f70030000`
fallback_hex: `9c86e0c1c01086e09d8d9f70030000e985e3ffff`

## Record 898

R2 — 1394bus.sys. Addresses: `{"rva": 33143}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 97]`.

original_span: `0fc8898774030000`
fallback_hex: `9c86e0c1c01086e09d898774030000e97be3ffff`

## Record 899

R2 — 1394bus.sys. Addresses: `{"rva": 33752}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 98]`.

original_span: `0fc88d8f70030000`
fallback_hex: `9c86e0c1c01086e09d8d8f70030000e9bce5ffff`

## Record 900

R2 — 1394bus.sys. Addresses: `{"rva": 33774}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 99]`.

original_span: `0fc8898774030000`
fallback_hex: `9c86e0c1c01086e09d898774030000e9b2e5ffff`

## Record 901

R2 — 1394bus.sys. Addresses: `{"rva": 33805}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 100]`.

original_span: `0fc833d289876c030000`
fallback_hex: `9c86e0c1c01086e09d33d289876c030000e9b1e5ffff`

## Record 902

R2 — 1394bus.sys. Addresses: `{"rva": 33978}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 101]`.

original_span: `0fc833d28b4d14`
fallback_hex: `9c86e0c1c01086e09d33d28b4d14e93ee6ffff`

## Record 903

R2 — 1394bus.sys. Addresses: `{"rva": 34200}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 102]`.

original_span: `0fc88b550c`
fallback_hex: `9c86e0c1c01086e09d8b550ce9fce6ffff`

## Record 904

R2 — 1394bus.sys. Addresses: `{"rva": 34216}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 103]`.

original_span: `0fc88901897a54`
fallback_hex: `9c86e0c1c01086e09d8901897a54e9ece6ffff`

## Record 905

R2 — 1394bus.sys. Addresses: `{"rva": 34666}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 104]`.

original_span: `0fc88d8f6c030000`
fallback_hex: `9c86e0c1c01086e09d8d8f6c030000e98ee8ffff`

## Record 906

R2 — 1394bus.sys. Addresses: `{"rva": 34782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[13, "new_changes", 105]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce9e2e8ffff`

## Record 907

R2 — acpi.sys. Addresses: `{"entry_rva": 9664, "guard_rva": 86816, "native_rva": 86944, "fallback_rva": 83136, "resume_rva": 9675}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[14, "sites", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff1ffff`
native_hex: `8bd083e2fcf00fb1110f85f1ffffffe917d2feff`

## Record 908

R2 — acpi.sys. Addresses: `{"rva": 9664}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[14, "new_changes", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
fallback_hex: `9cfa8b0189c283e2fcf08321fc39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de9dbe0feff`

## Record 909

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12353, "guard_rva": 37184, "native_rva": 37312, "fallback_rva": 35648, "resume_rva": 12358}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 0]`.

original_span: `0fc8894148`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff9ffff`
native_hex: `0fc8894148e97c9effff`

## Record 910

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12367, "guard_rva": 37328, "native_rva": 37456, "fallback_rva": 35680, "resume_rva": 12372}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 1]`.

original_span: `0fc889414c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff9ffff`
native_hex: `0fc889414ce9fa9dffff`

## Record 911

R2 — ohci1394.sys. Addresses: `{"entry_rva": 16242, "guard_rva": 37472, "native_rva": 37600, "fallback_rva": 35712, "resume_rva": 16249}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 2]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff8ffff`
native_hex: `0fc889018b4104e98dacffff`

## Record 912

R2 — ohci1394.sys. Addresses: `{"entry_rva": 16331, "guard_rva": 37616, "native_rva": 37744, "fallback_rva": 35744, "resume_rva": 16338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 3]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff8ffff`
native_hex: `0fc889018b4104e956acffff`

## Record 913

R2 — ohci1394.sys. Addresses: `{"entry_rva": 16690, "guard_rva": 37760, "native_rva": 37888, "fallback_rva": 35776, "resume_rva": 16697}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 4]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dff7ffff`
native_hex: `0fc889018b4104e92dadffff`

## Record 914

R2 — ohci1394.sys. Addresses: `{"entry_rva": 16781, "guard_rva": 37904, "native_rva": 38032, "fallback_rva": 35808, "resume_rva": 16788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 5]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96ff7ffff`
native_hex: `0fc889018b4104e9f8acffff`

## Record 915

R2 — ohci1394.sys. Addresses: `{"entry_rva": 17745, "guard_rva": 38048, "native_rva": 38176, "fallback_rva": 35840, "resume_rva": 17753}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 6]`.

original_span: `0fc88b3514700100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fff6ffff`
native_hex: `0fc88b3514700100e92cb0ffff`

## Record 916

R2 — ohci1394.sys. Addresses: `{"entry_rva": 17776, "guard_rva": 38192, "native_rva": 38320, "fallback_rva": 35872, "resume_rva": 17784}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 7]`.

original_span: `0fc88b8bcc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ff6ffff`
native_hex: `0fc88b8bcc000000e9bbafffff`

## Record 917

R2 — ohci1394.sys. Addresses: `{"entry_rva": 17839, "guard_rva": 38336, "native_rva": 38464, "fallback_rva": 35904, "resume_rva": 17845}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 8]`.

original_span: `0fc88bf833c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ff6ffff`
native_hex: `0fc88bf833c0e96aafffff`

## Record 918

R2 — ohci1394.sys. Addresses: `{"entry_rva": 17886, "guard_rva": 38480, "native_rva": 38608, "fallback_rva": 35936, "resume_rva": 17894}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 9]`.

original_span: `0fc88b8bcc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff5ffff`
native_hex: `0fc88b8bcc000000e909afffff`

## Record 919

R2 — ohci1394.sys. Addresses: `{"entry_rva": 26710, "guard_rva": 38624, "native_rva": 38752, "fallback_rva": 35968, "resume_rva": 26717}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 10]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff5ffff`
native_hex: `0fc889068b4604e9f1d0ffff`

## Record 920

R2 — ohci1394.sys. Addresses: `{"entry_rva": 26723, "guard_rva": 38768, "native_rva": 38896, "fallback_rva": 36000, "resume_rva": 26728}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 11]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff4ffff`
native_hex: `0fc8894604e96ed0ffff`

## Record 921

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27001, "guard_rva": 38912, "native_rva": 39040, "fallback_rva": 36032, "resume_rva": 27008}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 12]`.

original_span: `0fc889068945d0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff4ffff`
native_hex: `0fc889068945d0e9f4d0ffff`

## Record 922

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27032, "guard_rva": 39056, "native_rva": 39184, "fallback_rva": 36064, "resume_rva": 27039}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 13]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff3ffff`
native_hex: `0fc889068b4604e983d0ffff`

## Record 923

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27140, "guard_rva": 39200, "native_rva": 39328, "fallback_rva": 36096, "resume_rva": 27147}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 14]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff3ffff`
native_hex: `0fc889068b4604e95fd0ffff`

## Record 924

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27153, "guard_rva": 39344, "native_rva": 39472, "fallback_rva": 36128, "resume_rva": 27158}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 15]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff3ffff`
native_hex: `0fc8894604e9dccfffff`

## Record 925

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27197, "guard_rva": 39488, "native_rva": 39616, "fallback_rva": 36160, "resume_rva": 27204}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 16]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff2ffff`
native_hex: `0fc889068b4604e978cfffff`

## Record 926

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27526, "guard_rva": 39632, "native_rva": 39760, "fallback_rva": 36192, "resume_rva": 27534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 17]`.

original_span: `0fc88b8be0000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff2ffff`
native_hex: `0fc88b8be0000000e931d0ffff`

## Record 927

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27552, "guard_rva": 39776, "native_rva": 39904, "fallback_rva": 36224, "resume_rva": 27560}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 18]`.

original_span: `0fc88b8be0000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff1ffff`
native_hex: `0fc88b8be0000000e9bbcfffff`

## Record 928

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27695, "guard_rva": 39920, "native_rva": 40048, "fallback_rva": 36256, "resume_rva": 27702}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 19]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff1ffff`
native_hex: `0fc889068b4604e9bacfffff`

## Record 929

R2 — ohci1394.sys. Addresses: `{"entry_rva": 27724, "guard_rva": 40064, "native_rva": 40192, "fallback_rva": 36288, "resume_rva": 27731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "sites", 20]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dff0ffff`
native_hex: `0fc889068b4604e947cfffff`

## Record 930

R2 — ohci1394.sys. Addresses: `{"rva": 12353}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 0]`.

original_span: `0fc8894148`
fallback_hex: `9c86e0c1c01086e09d894148e9f5a4ffff`

## Record 931

R2 — ohci1394.sys. Addresses: `{"rva": 12367}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 1]`.

original_span: `0fc889414c`
fallback_hex: `9c86e0c1c01086e09d89414ce9e3a4ffff`

## Record 932

R2 — ohci1394.sys. Addresses: `{"rva": 16242}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 2]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e9e6b3ffff`

## Record 933

R2 — ohci1394.sys. Addresses: `{"rva": 16331}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 3]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e91fb4ffff`

## Record 934

R2 — ohci1394.sys. Addresses: `{"rva": 16690}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 4]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e966b5ffff`

## Record 935

R2 — ohci1394.sys. Addresses: `{"rva": 16781}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 5]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e9a1b5ffff`

## Record 936

R2 — ohci1394.sys. Addresses: `{"rva": 17745}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 6]`.

original_span: `0fc88b3514700100`
fallback_hex: `9c86e0c1c01086e09d8b3514700100e945b9ffff`

## Record 937

R2 — ohci1394.sys. Addresses: `{"rva": 17776}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 7]`.

original_span: `0fc88b8bcc000000`
fallback_hex: `9c86e0c1c01086e09d8b8bcc000000e944b9ffff`

## Record 938

R2 — ohci1394.sys. Addresses: `{"rva": 17839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 8]`.

original_span: `0fc88bf833c0`
fallback_hex: `9c86e0c1c01086e09d8bf833c0e963b9ffff`

## Record 939

R2 — ohci1394.sys. Addresses: `{"rva": 17886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 9]`.

original_span: `0fc88b8bcc000000`
fallback_hex: `9c86e0c1c01086e09d8b8bcc000000e972b9ffff`

## Record 940

R2 — ohci1394.sys. Addresses: `{"rva": 26710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 10]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9cadbffff`

## Record 941

R2 — ohci1394.sys. Addresses: `{"rva": 26723}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 11]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9b7dbffff`

## Record 942

R2 — ohci1394.sys. Addresses: `{"rva": 27001}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 12]`.

original_span: `0fc889068945d0`
fallback_hex: `9c86e0c1c01086e09d89068945d0e9addcffff`

## Record 943

R2 — ohci1394.sys. Addresses: `{"rva": 27032}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 13]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9acdcffff`

## Record 944

R2 — ohci1394.sys. Addresses: `{"rva": 27140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 14]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9f8dcffff`

## Record 945

R2 — ohci1394.sys. Addresses: `{"rva": 27153}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 15]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9e5dcffff`

## Record 946

R2 — ohci1394.sys. Addresses: `{"rva": 27197}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 16]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9f1dcffff`

## Record 947

R2 — ohci1394.sys. Addresses: `{"rva": 27526}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 17]`.

original_span: `0fc88b8be0000000`
fallback_hex: `9c86e0c1c01086e09d8b8be0000000e91adeffff`

## Record 948

R2 — ohci1394.sys. Addresses: `{"rva": 27552}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 18]`.

original_span: `0fc88b8be0000000`
fallback_hex: `9c86e0c1c01086e09d8b8be0000000e914deffff`

## Record 949

R2 — ohci1394.sys. Addresses: `{"rva": 27695}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 19]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e983deffff`

## Record 950

R2 — ohci1394.sys. Addresses: `{"rva": 27724}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[15, "new_changes", 20]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e980deffff`

## Record 951

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7468, "guard_rva": 35904, "native_rva": 36032, "fallback_rva": 32592, "resume_rva": 7473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 0]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff2ffff`
native_hex: `0fc8c1e002e96790ffff`

## Record 952

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7499, "guard_rva": 36048, "native_rva": 36176, "fallback_rva": 32624, "resume_rva": 7504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 1]`.

original_span: `0fc8ff45f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff2ffff`
native_hex: `0fc8ff45f0e9f68fffff`

## Record 953

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7521, "guard_rva": 36192, "native_rva": 36320, "fallback_rva": 32656, "resume_rva": 7526}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 2]`.

original_span: `0fc8ff45f0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff1ffff`
native_hex: `0fc8ff45f0e97c8fffff`

## Record 954

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7543, "guard_rva": 36336, "native_rva": 36464, "fallback_rva": 32688, "resume_rva": 7548}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 3]`.

original_span: `0fc8894104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff1ffff`
native_hex: `0fc8894104e9028fffff`

## Record 955

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7711, "guard_rva": 36480, "native_rva": 36608, "fallback_rva": 32720, "resume_rva": 7716}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 4]`.

original_span: `0fc8894104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff0ffff`
native_hex: `0fc8894104e91a8fffff`

## Record 956

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7855, "guard_rva": 36624, "native_rva": 36752, "fallback_rva": 32752, "resume_rva": 7860}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 5]`.

original_span: `0fc88b4de8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff0ffff`
native_hex: `0fc88b4de8e91a8fffff`

## Record 957

R2 — sbp2port.sys. Addresses: `{"entry_rva": 7925, "guard_rva": 36768, "native_rva": 36896, "fallback_rva": 32784, "resume_rva": 7930}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 6]`.

original_span: `0fc88b4dd0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff0ffff`
native_hex: `0fc88b4dd0e9d08effff`

## Record 958

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8111, "guard_rva": 36912, "native_rva": 37040, "fallback_rva": 32816, "resume_rva": 8116}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 7]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fefffff`
native_hex: `0fc8c1e810e9fa8effff`

## Record 959

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8332, "guard_rva": 37056, "native_rva": 37184, "fallback_rva": 32848, "resume_rva": 8337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 8]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fefffff`
native_hex: `0fc8894604e9478fffff`

## Record 960

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8419, "guard_rva": 37200, "native_rva": 37328, "fallback_rva": 32880, "resume_rva": 8424}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 9]`.

original_span: `0fc88b4de8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfeeffff`
native_hex: `0fc88b4de8e90e8fffff`

## Record 961

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8688, "guard_rva": 37344, "native_rva": 37472, "fallback_rva": 32912, "resume_rva": 8693}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 10]`.

original_span: `0fc88b7d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94feeffff`
native_hex: `0fc88b7d0ce98b8fffff`

## Record 962

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8733, "guard_rva": 37488, "native_rva": 37616, "fallback_rva": 32944, "resume_rva": 8738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 11]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfedffff`
native_hex: `0fc8c1e810e9288fffff`

## Record 963

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9065, "guard_rva": 37632, "native_rva": 37760, "fallback_rva": 32976, "resume_rva": 9072}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 12]`.

original_span: `0fc88b0ec1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fedffff`
native_hex: `0fc88b0ec1e810e9e48fffff`

## Record 964

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9655, "guard_rva": 37776, "native_rva": 37904, "fallback_rva": 33008, "resume_rva": 9660}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 13]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffecffff`
native_hex: `0fc88b511ce9a291ffff`

## Record 965

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9675, "guard_rva": 37920, "native_rva": 38048, "fallback_rva": 33040, "resume_rva": 9680}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 14]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fecffff`
native_hex: `0fc88b511ce92691ffff`

## Record 966

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9709, "guard_rva": 38064, "native_rva": 38192, "fallback_rva": 33072, "resume_rva": 9714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 15]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fecffff`
native_hex: `0fc88b511ce9b890ffff`

## Record 967

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9729, "guard_rva": 38208, "native_rva": 38336, "fallback_rva": 33104, "resume_rva": 9734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 16]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afebffff`
native_hex: `0fc88b511ce93c90ffff`

## Record 968

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9880, "guard_rva": 38352, "native_rva": 38480, "fallback_rva": 33136, "resume_rva": 9885}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 17]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93febffff`
native_hex: `0fc8894610e94390ffff`

## Record 969

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9912, "guard_rva": 38496, "native_rva": 38624, "fallback_rva": 33168, "resume_rva": 9917}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 18]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfeaffff`
native_hex: `0fc8894618e9d38fffff`

## Record 970

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9926, "guard_rva": 38640, "native_rva": 38768, "fallback_rva": 33200, "resume_rva": 9931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 19]`.

original_span: `0fc889461c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95feaffff`
native_hex: `0fc889461ce9518fffff`

## Record 971

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10039, "guard_rva": 38784, "native_rva": 38912, "fallback_rva": 33232, "resume_rva": 10044}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 20]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe9ffff`
native_hex: `0fc8894608e9328fffff`

## Record 972

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10053, "guard_rva": 38928, "native_rva": 39056, "fallback_rva": 33264, "resume_rva": 10058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 21]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe9ffff`
native_hex: `0fc889460ce9b08effff`

## Record 973

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10067, "guard_rva": 39072, "native_rva": 39200, "fallback_rva": 33296, "resume_rva": 10072}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 22]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe9ffff`
native_hex: `0fc8894610e92e8effff`

## Record 974

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10081, "guard_rva": 39216, "native_rva": 39344, "fallback_rva": 33328, "resume_rva": 10086}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 23]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe8ffff`
native_hex: `0fc8894614e9ac8dffff`

## Record 975

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10113, "guard_rva": 39360, "native_rva": 39488, "fallback_rva": 33360, "resume_rva": 10118}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 24]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe8ffff`
native_hex: `0fc8894618e93c8dffff`

## Record 976

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10127, "guard_rva": 39504, "native_rva": 39632, "fallback_rva": 33392, "resume_rva": 10133}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 25]`.

original_span: `0fc8834dfcff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe7ffff`
native_hex: `0fc8834dfcffe9ba8cffff`

## Record 977

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10347, "guard_rva": 39648, "native_rva": 39776, "fallback_rva": 33424, "resume_rva": 10354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 26]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe7ffff`
native_hex: `0fc889068b4604e9068dffff`

## Record 978

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10360, "guard_rva": 39792, "native_rva": 39920, "fallback_rva": 33456, "resume_rva": 10365}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 27]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe6ffff`
native_hex: `0fc8894604e9838cffff`

## Record 979

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10374, "guard_rva": 39936, "native_rva": 40064, "fallback_rva": 33488, "resume_rva": 10379}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 28]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe6ffff`
native_hex: `0fc8894608e9018cffff`

## Record 980

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10388, "guard_rva": 40080, "native_rva": 40208, "fallback_rva": 33520, "resume_rva": 10393}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 29]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe5ffff`
native_hex: `0fc889460ce97f8bffff`

## Record 981

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10402, "guard_rva": 40224, "native_rva": 40352, "fallback_rva": 33552, "resume_rva": 10407}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 30]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe5ffff`
native_hex: `0fc8894610e9fd8affff`

## Record 982

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10416, "guard_rva": 40368, "native_rva": 40496, "fallback_rva": 33584, "resume_rva": 10421}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 31]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe5ffff`
native_hex: `0fc8894614e97b8affff`

## Record 983

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10448, "guard_rva": 40512, "native_rva": 40640, "fallback_rva": 33616, "resume_rva": 10453}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 32]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe4ffff`
native_hex: `0fc8894618e90b8affff`

## Record 984

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10462, "guard_rva": 40656, "native_rva": 40784, "fallback_rva": 33648, "resume_rva": 10467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 33]`.

original_span: `0fc889461c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe4ffff`
native_hex: `0fc889461ce98989ffff`

## Record 985

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10809, "guard_rva": 40800, "native_rva": 40928, "fallback_rva": 33680, "resume_rva": 10816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 34]`.

original_span: `0fc889038b4304`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe3ffff`
native_hex: `0fc889038b4304e9548affff`

## Record 986

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10822, "guard_rva": 40944, "native_rva": 41072, "fallback_rva": 33712, "resume_rva": 10828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 35]`.

original_span: `0fc853894304`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe3ffff`
native_hex: `0fc853894304e9d189ffff`

## Record 987

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11057, "guard_rva": 41088, "native_rva": 41216, "fallback_rva": 33744, "resume_rva": 11067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 36]`.

original_span: `0fc889018b865c020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe2ffff`
native_hex: `0fc889018b865c020000e92c8affff`

## Record 988

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11073, "guard_rva": 41232, "native_rva": 41360, "fallback_rva": 33776, "resume_rva": 11081}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 37]`.

original_span: `0fc889865c020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe2ffff`
native_hex: `0fc889865c020000e9ac89ffff`

## Record 989

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11093, "guard_rva": 41376, "native_rva": 41504, "fallback_rva": 33808, "resume_rva": 11102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 38]`.

original_span: `0fc8668b8e5c020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe2ffff`
native_hex: `0fc8668b8e5c020000e93089ffff`

## Record 990

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11891, "guard_rva": 41520, "native_rva": 41648, "fallback_rva": 33840, "resume_rva": 11899}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 39]`.

original_span: `0fc88d96a4010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe1ffff`
native_hex: `0fc88d96a4010000e9be8bffff`

## Record 991

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11909, "guard_rva": 41664, "native_rva": 41792, "fallback_rva": 33872, "resume_rva": 11919}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 40]`.

original_span: `0fc889028b8640010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe1ffff`
native_hex: `0fc889028b8640010000e9408bffff`

## Record 992

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11931, "guard_rva": 41808, "native_rva": 41936, "fallback_rva": 33904, "resume_rva": 11936}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 41]`.

original_span: `0fc8518902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe0ffff`
native_hex: `0fc8518902e9c68affff`

## Record 993

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12168, "guard_rva": 41952, "native_rva": 42080, "fallback_rva": 33936, "resume_rva": 12176}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 42]`.

original_span: `0fc8890166833901`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe0ffff`
native_hex: `0fc8890166833901e9238bffff`

## Record 994

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12206, "guard_rva": 42096, "native_rva": 42224, "fallback_rva": 33968, "resume_rva": 12213}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 43]`.

original_span: `0fc88901668b01`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdfffff`
native_hex: `0fc88901668b01e9b98affff`

## Record 995

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12340, "guard_rva": 42240, "native_rva": 42368, "fallback_rva": 34000, "resume_rva": 12348}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 44]`.

original_span: `0fc88d96ec010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdfffff`
native_hex: `0fc88d96ec010000e9af8affff`

## Record 996

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12358, "guard_rva": 42384, "native_rva": 42512, "fallback_rva": 34032, "resume_rva": 12363}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 45]`.

original_span: `0fc8518902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffdeffff`
native_hex: `0fc8518902e9318affff`

## Record 997

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13524, "guard_rva": 42528, "native_rva": 42656, "fallback_rva": 34064, "resume_rva": 13529}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 46]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fdeffff`
native_hex: `0fc88b4dfce92f8effff`

## Record 998

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13544, "guard_rva": 42672, "native_rva": 42800, "fallback_rva": 34096, "resume_rva": 13549}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 47]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fdeffff`
native_hex: `0fc88b4dfce9b38dffff`

## Record 999

R2 — sbp2port.sys. Addresses: `{"entry_rva": 14070, "guard_rva": 42816, "native_rva": 42944, "fallback_rva": 34128, "resume_rva": 14075}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 48]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afddffff`
native_hex: `0fc88b4dfce9318fffff`

## Record 1000

R2 — sbp2port.sys. Addresses: `{"entry_rva": 14090, "guard_rva": 42960, "native_rva": 43088, "fallback_rva": 34160, "resume_rva": 14095}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 49]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fddffff`
native_hex: `0fc88b4dfce9b58effff`

## Record 1001

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20435, "guard_rva": 43104, "native_rva": 43232, "fallback_rva": 34192, "resume_rva": 20440}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 50]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdcffff`
native_hex: `0fc88b4a1ce9eea6ffff`

## Record 1002

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20455, "guard_rva": 43248, "native_rva": 43376, "fallback_rva": 34224, "resume_rva": 20460}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 51]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdcffff`
native_hex: `0fc88b4a1ce972a6ffff`

## Record 1003

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20493, "guard_rva": 43392, "native_rva": 43520, "fallback_rva": 34256, "resume_rva": 20498}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 52]`.

original_span: `0fc88b5a38`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efdbffff`
native_hex: `0fc88b5a38e908a6ffff`

## Record 1004

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20514, "guard_rva": 43536, "native_rva": 43664, "fallback_rva": 34288, "resume_rva": 20519}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 53]`.

original_span: `0fc88b5a38`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fdbffff`
native_hex: `0fc88b5a38e98da5ffff`

## Record 1005

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20600, "guard_rva": 43680, "native_rva": 43808, "fallback_rva": 34320, "resume_rva": 20605}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 54]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fdbffff`
native_hex: `0fc88b4a1ce953a5ffff`

## Record 1006

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20620, "guard_rva": 43824, "native_rva": 43952, "fallback_rva": 34352, "resume_rva": 20625}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 55]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdaffff`
native_hex: `0fc88b4a1ce9d7a4ffff`

## Record 1007

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20805, "guard_rva": 43968, "native_rva": 44096, "fallback_rva": 34384, "resume_rva": 20810}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 56]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdaffff`
native_hex: `0fc88b4a1ce900a5ffff`

## Record 1008

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20961, "guard_rva": 44112, "native_rva": 44240, "fallback_rva": 34416, "resume_rva": 20966}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 57]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd9ffff`
native_hex: `0fc88945f8e90ca5ffff`

## Record 1009

R2 — sbp2port.sys. Addresses: `{"entry_rva": 20969, "guard_rva": 44256, "native_rva": 44384, "fallback_rva": 34448, "resume_rva": 20974}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 58]`.

original_span: `0fc88b4df8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd9ffff`
native_hex: `0fc88b4df8e984a4ffff`

## Record 1010

R2 — sbp2port.sys. Addresses: `{"entry_rva": 21059, "guard_rva": 44400, "native_rva": 44528, "fallback_rva": 34480, "resume_rva": 21064}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 59]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd8ffff`
native_hex: `0fc88945f8e94ea4ffff`

## Record 1011

R2 — sbp2port.sys. Addresses: `{"entry_rva": 21067, "guard_rva": 44544, "native_rva": 44672, "fallback_rva": 34512, "resume_rva": 21072}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 60]`.

original_span: `0fc88b4df8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd8ffff`
native_hex: `0fc88b4df8e9c6a3ffff`

## Record 1012

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27652, "guard_rva": 44688, "native_rva": 44816, "fallback_rva": 34544, "resume_rva": 27657}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 61]`.

original_span: `0fc88b5d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd7ffff`
native_hex: `0fc88b5d08e9efbcffff`

## Record 1013

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27673, "guard_rva": 44832, "native_rva": 44960, "fallback_rva": 34576, "resume_rva": 27680}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 62]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd7ffff`
native_hex: `0fc88bc88b431ce974bcffff`

## Record 1014

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27686, "guard_rva": 44976, "native_rva": 45104, "fallback_rva": 34608, "resume_rva": 27691}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 63]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd7ffff`
native_hex: `0fc8ff7510e9f1bbffff`

## Record 1015

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27725, "guard_rva": 45120, "native_rva": 45248, "fallback_rva": 34640, "resume_rva": 27732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 64]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd6ffff`
native_hex: `0fc88bc88b431ce988bbffff`

## Record 1016

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27738, "guard_rva": 45264, "native_rva": 45392, "fallback_rva": 34672, "resume_rva": 27743}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 65]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd6ffff`
native_hex: `0fc8ff7510e905bbffff`

## Record 1017

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27798, "guard_rva": 45408, "native_rva": 45536, "fallback_rva": 34704, "resume_rva": 27805}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 66]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd5ffff`
native_hex: `0fc88bc88b431ce9b1baffff`

## Record 1018

R2 — sbp2port.sys. Addresses: `{"entry_rva": 27811, "guard_rva": 45552, "native_rva": 45680, "fallback_rva": 34736, "resume_rva": 27816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 67]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd5ffff`
native_hex: `0fc8ff7510e92ebaffff`

## Record 1019

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29302, "guard_rva": 45696, "native_rva": 45824, "fallback_rva": 34768, "resume_rva": 29309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 68]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd4ffff`
native_hex: `0fc8a900000080e971bfffff`

## Record 1020

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29520, "guard_rva": 45840, "native_rva": 45968, "fallback_rva": 34800, "resume_rva": 29527}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 69]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd4ffff`
native_hex: `0fc8a900000080e9bbbfffff`

## Record 1021

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29734, "guard_rva": 45984, "native_rva": 46112, "fallback_rva": 34832, "resume_rva": 29741}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 70]`.

original_span: `0fc88bd08b411c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd4ffff`
native_hex: `0fc88bd08b411ce901c0ffff`

## Record 1022

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29753, "guard_rva": 46128, "native_rva": 46256, "fallback_rva": 34864, "resume_rva": 29760}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 71]`.

original_span: `0fc852508d45b8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd3ffff`
native_hex: `0fc852508d45b8e984bfffff`

## Record 1023

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29974, "guard_rva": 46272, "native_rva": 46400, "fallback_rva": 34896, "resume_rva": 29981}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "sites", 72]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd3ffff`
native_hex: `0fc8a900000080e9d1bfffff`

## Record 1024

R2 — sbp2port.sys. Addresses: `{"rva": 7468}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 0]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e9d09dffff`

## Record 1025

R2 — sbp2port.sys. Addresses: `{"rva": 7499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 1]`.

original_span: `0fc8ff45f0`
fallback_hex: `9c86e0c1c01086e09dff45f0e9cf9dffff`

## Record 1026

R2 — sbp2port.sys. Addresses: `{"rva": 7521}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 2]`.

original_span: `0fc8ff45f0`
fallback_hex: `9c86e0c1c01086e09dff45f0e9c59dffff`

## Record 1027

R2 — sbp2port.sys. Addresses: `{"rva": 7543}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 3]`.

original_span: `0fc8894104`
fallback_hex: `9c86e0c1c01086e09d894104e9bb9dffff`

## Record 1028

R2 — sbp2port.sys. Addresses: `{"rva": 7711}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 4]`.

original_span: `0fc8894104`
fallback_hex: `9c86e0c1c01086e09d894104e9439effff`

## Record 1029

R2 — sbp2port.sys. Addresses: `{"rva": 7855}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 5]`.

original_span: `0fc88b4de8`
fallback_hex: `9c86e0c1c01086e09d8b4de8e9b39effff`

## Record 1030

R2 — sbp2port.sys. Addresses: `{"rva": 7925}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 6]`.

original_span: `0fc88b4dd0`
fallback_hex: `9c86e0c1c01086e09d8b4dd0e9d99effff`

## Record 1031

R2 — sbp2port.sys. Addresses: `{"rva": 8111}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 7]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9739fffff`

## Record 1032

R2 — sbp2port.sys. Addresses: `{"rva": 8332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 8]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e930a0ffff`

## Record 1033

R2 — sbp2port.sys. Addresses: `{"rva": 8419}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 9]`.

original_span: `0fc88b4de8`
fallback_hex: `9c86e0c1c01086e09d8b4de8e967a0ffff`

## Record 1034

R2 — sbp2port.sys. Addresses: `{"rva": 8688}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 10]`.

original_span: `0fc88b7d0c`
fallback_hex: `9c86e0c1c01086e09d8b7d0ce954a1ffff`

## Record 1035

R2 — sbp2port.sys. Addresses: `{"rva": 8733}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 11]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e961a1ffff`

## Record 1036

R2 — sbp2port.sys. Addresses: `{"rva": 9065}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 12]`.

original_span: `0fc88b0ec1e810`
fallback_hex: `9c86e0c1c01086e09d8b0ec1e810e98da2ffff`

## Record 1037

R2 — sbp2port.sys. Addresses: `{"rva": 9655}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 13]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce9bba4ffff`

## Record 1038

R2 — sbp2port.sys. Addresses: `{"rva": 9675}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 14]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce9afa4ffff`

## Record 1039

R2 — sbp2port.sys. Addresses: `{"rva": 9709}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 15]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce9b1a4ffff`

## Record 1040

R2 — sbp2port.sys. Addresses: `{"rva": 9729}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 16]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce9a5a4ffff`

## Record 1041

R2 — sbp2port.sys. Addresses: `{"rva": 9880}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 17]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e91ca5ffff`

## Record 1042

R2 — sbp2port.sys. Addresses: `{"rva": 9912}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 18]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e91ca5ffff`

## Record 1043

R2 — sbp2port.sys. Addresses: `{"rva": 9926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 19]`.

original_span: `0fc889461c`
fallback_hex: `9c86e0c1c01086e09d89461ce90aa5ffff`

## Record 1044

R2 — sbp2port.sys. Addresses: `{"rva": 10039}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 20]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e95ba5ffff`

## Record 1045

R2 — sbp2port.sys. Addresses: `{"rva": 10053}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 21]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce949a5ffff`

## Record 1046

R2 — sbp2port.sys. Addresses: `{"rva": 10067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 22]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e937a5ffff`

## Record 1047

R2 — sbp2port.sys. Addresses: `{"rva": 10081}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 23]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e925a5ffff`

## Record 1048

R2 — sbp2port.sys. Addresses: `{"rva": 10113}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 24]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e925a5ffff`

## Record 1049

R2 — sbp2port.sys. Addresses: `{"rva": 10127}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 25]`.

original_span: `0fc8834dfcff`
fallback_hex: `9c86e0c1c01086e09d834dfcffe913a5ffff`

## Record 1050

R2 — sbp2port.sys. Addresses: `{"rva": 10347}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 26]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9cfa5ffff`

## Record 1051

R2 — sbp2port.sys. Addresses: `{"rva": 10360}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 27]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9bca5ffff`

## Record 1052

R2 — sbp2port.sys. Addresses: `{"rva": 10374}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 28]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e9aaa5ffff`

## Record 1053

R2 — sbp2port.sys. Addresses: `{"rva": 10388}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 29]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce998a5ffff`

## Record 1054

R2 — sbp2port.sys. Addresses: `{"rva": 10402}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 30]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e986a5ffff`

## Record 1055

R2 — sbp2port.sys. Addresses: `{"rva": 10416}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 31]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e974a5ffff`

## Record 1056

R2 — sbp2port.sys. Addresses: `{"rva": 10448}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 32]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e974a5ffff`

## Record 1057

R2 — sbp2port.sys. Addresses: `{"rva": 10462}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 33]`.

original_span: `0fc889461c`
fallback_hex: `9c86e0c1c01086e09d89461ce962a5ffff`

## Record 1058

R2 — sbp2port.sys. Addresses: `{"rva": 10809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 34]`.

original_span: `0fc889038b4304`
fallback_hex: `9c86e0c1c01086e09d89038b4304e99da6ffff`

## Record 1059

R2 — sbp2port.sys. Addresses: `{"rva": 10822}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 35]`.

original_span: `0fc853894304`
fallback_hex: `9c86e0c1c01086e09d53894304e98aa6ffff`

## Record 1060

R2 — sbp2port.sys. Addresses: `{"rva": 11057}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 36]`.

original_span: `0fc889018b865c020000`
fallback_hex: `9c86e0c1c01086e09d89018b865c020000e955a7ffff`

## Record 1061

R2 — sbp2port.sys. Addresses: `{"rva": 11073}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 37]`.

original_span: `0fc889865c020000`
fallback_hex: `9c86e0c1c01086e09d89865c020000e945a7ffff`

## Record 1062

R2 — sbp2port.sys. Addresses: `{"rva": 11093}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 38]`.

original_span: `0fc8668b8e5c020000`
fallback_hex: `9c86e0c1c01086e09d668b8e5c020000e939a7ffff`

## Record 1063

R2 — sbp2port.sys. Addresses: `{"rva": 11891}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 39]`.

original_span: `0fc88d96a4010000`
fallback_hex: `9c86e0c1c01086e09d8d96a4010000e937aaffff`

## Record 1064

R2 — sbp2port.sys. Addresses: `{"rva": 11909}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 40]`.

original_span: `0fc889028b8640010000`
fallback_hex: `9c86e0c1c01086e09d89028b8640010000e929aaffff`

## Record 1065

R2 — sbp2port.sys. Addresses: `{"rva": 11931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 41]`.

original_span: `0fc8518902`
fallback_hex: `9c86e0c1c01086e09d518902e91faaffff`

## Record 1066

R2 — sbp2port.sys. Addresses: `{"rva": 12168}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 42]`.

original_span: `0fc8890166833901`
fallback_hex: `9c86e0c1c01086e09d890166833901e9ecaaffff`

## Record 1067

R2 — sbp2port.sys. Addresses: `{"rva": 12206}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 43]`.

original_span: `0fc88901668b01`
fallback_hex: `9c86e0c1c01086e09d8901668b01e9f2aaffff`

## Record 1068

R2 — sbp2port.sys. Addresses: `{"rva": 12340}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 44]`.

original_span: `0fc88d96ec010000`
fallback_hex: `9c86e0c1c01086e09d8d96ec010000e958abffff`

## Record 1069

R2 — sbp2port.sys. Addresses: `{"rva": 12358}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 45]`.

original_span: `0fc8518902`
fallback_hex: `9c86e0c1c01086e09d518902e94aabffff`

## Record 1070

R2 — sbp2port.sys. Addresses: `{"rva": 13524}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 46]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce9b8afffff`

## Record 1071

R2 — sbp2port.sys. Addresses: `{"rva": 13544}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 47]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce9acafffff`

## Record 1072

R2 — sbp2port.sys. Addresses: `{"rva": 14070}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 48]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce99ab1ffff`

## Record 1073

R2 — sbp2port.sys. Addresses: `{"rva": 14090}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 49]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce98eb1ffff`

## Record 1074

R2 — sbp2port.sys. Addresses: `{"rva": 20435}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 50]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce937caffff`

## Record 1075

R2 — sbp2port.sys. Addresses: `{"rva": 20455}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 51]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce92bcaffff`

## Record 1076

R2 — sbp2port.sys. Addresses: `{"rva": 20493}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 52]`.

original_span: `0fc88b5a38`
fallback_hex: `9c86e0c1c01086e09d8b5a38e931caffff`

## Record 1077

R2 — sbp2port.sys. Addresses: `{"rva": 20514}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 53]`.

original_span: `0fc88b5a38`
fallback_hex: `9c86e0c1c01086e09d8b5a38e926caffff`

## Record 1078

R2 — sbp2port.sys. Addresses: `{"rva": 20600}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 54]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce95ccaffff`

## Record 1079

R2 — sbp2port.sys. Addresses: `{"rva": 20620}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 55]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce950caffff`

## Record 1080

R2 — sbp2port.sys. Addresses: `{"rva": 20805}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 56]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce9e9caffff`

## Record 1081

R2 — sbp2port.sys. Addresses: `{"rva": 20961}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 57]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e965cbffff`

## Record 1082

R2 — sbp2port.sys. Addresses: `{"rva": 20969}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 58]`.

original_span: `0fc88b4df8`
fallback_hex: `9c86e0c1c01086e09d8b4df8e94dcbffff`

## Record 1083

R2 — sbp2port.sys. Addresses: `{"rva": 21059}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 59]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e987cbffff`

## Record 1084

R2 — sbp2port.sys. Addresses: `{"rva": 21067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 60]`.

original_span: `0fc88b4df8`
fallback_hex: `9c86e0c1c01086e09d8b4df8e96fcbffff`

## Record 1085

R2 — sbp2port.sys. Addresses: `{"rva": 27652}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 61]`.

original_span: `0fc88b5d08`
fallback_hex: `9c86e0c1c01086e09d8b5d08e908e5ffff`

## Record 1086

R2 — sbp2port.sys. Addresses: `{"rva": 27673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 62]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce9fde4ffff`

## Record 1087

R2 — sbp2port.sys. Addresses: `{"rva": 27686}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 63]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e9eae4ffff`

## Record 1088

R2 — sbp2port.sys. Addresses: `{"rva": 27725}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 64]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce9f1e4ffff`

## Record 1089

R2 — sbp2port.sys. Addresses: `{"rva": 27738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 65]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e9dee4ffff`

## Record 1090

R2 — sbp2port.sys. Addresses: `{"rva": 27798}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 66]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce9fae4ffff`

## Record 1091

R2 — sbp2port.sys. Addresses: `{"rva": 27811}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 67]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e9e7e4ffff`

## Record 1092

R2 — sbp2port.sys. Addresses: `{"rva": 29302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 68]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e99aeaffff`

## Record 1093

R2 — sbp2port.sys. Addresses: `{"rva": 29520}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 69]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e954ebffff`

## Record 1094

R2 — sbp2port.sys. Addresses: `{"rva": 29734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 70]`.

original_span: `0fc88bd08b411c`
fallback_hex: `9c86e0c1c01086e09d8bd08b411ce90aecffff`

## Record 1095

R2 — sbp2port.sys. Addresses: `{"rva": 29753}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 71]`.

original_span: `0fc852508d45b8`
fallback_hex: `9c86e0c1c01086e09d52508d45b8e9fdebffff`

## Record 1096

R2 — sbp2port.sys. Addresses: `{"rva": 29974}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[16, "new_changes", 72]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9baecffff`

## Record 1097

R2 — msyuv.dll. Addresses: `{"entry_rva": 7523, "guard_rva": 40960, "native_rva": 41088, "fallback_rva": 36864, "resume_rva": 7528}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[17, "sites", 0]`.

original_span: `0fc8c1c010`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fefffff`
native_hex: `0fc8c1c010e9de7cffff`

## Record 1098

R2 — msyuv.dll. Addresses: `{"entry_rva": 7858, "guard_rva": 41104, "native_rva": 41232, "fallback_rva": 36896, "resume_rva": 7863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[17, "sites", 1]`.

original_span: `0fc8c1c008`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fefffff`
native_hex: `0fc8c1c008e99d7dffff`

## Record 1099

R2 — msyuv.dll. Addresses: `{"rva": 7523}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[17, "new_changes", 0]`.

original_span: `0fc8c1c010`
fallback_hex: `9c86e0c1c01086e09dc1c010e9578dffff`

## Record 1100

R2 — msyuv.dll. Addresses: `{"rva": 7858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[17, "new_changes", 1]`.

original_span: `0fc8c1c008`
fallback_hex: `9c86e0c1c01086e09dc1c008e9868effff`

## Record 1101

R2 — wmregdel.exe. Addresses: `{"entry_rva": 78435, "guard_rva": 315392, "native_rva": 315520, "fallback_rva": 299008, "resume_rva": 78440}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[18, "sites", 0]`.

original_span: `0fc8c1e808`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fbfffff`
native_hex: `0fc8c1e808e9de61fcff`

## Record 1102

R2 — wmregdel.exe. Addresses: `{"rva": 78435}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[18, "new_changes", 0]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e957a2fcff`

## Record 1103

R2 — aha894x.sys. Addresses: `{"entry_rva": 1484, "guard_rva": 36592, "native_rva": 36720, "fallback_rva": 33344, "resume_rva": 1489}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 0]`.

original_span: `0fc8c1e804`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff2ffff`
native_hex: `0fc8c1e804e95776ffff`

## Record 1104

R2 — aha894x.sys. Addresses: `{"entry_rva": 2550, "guard_rva": 36736, "native_rva": 36864, "fallback_rva": 33376, "resume_rva": 2555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 1]`.

original_span: `0fc88b4e14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff2ffff`
native_hex: `0fc88b4e14e9f179ffff`

## Record 1105

R2 — aha894x.sys. Addresses: `{"entry_rva": 7453, "guard_rva": 36880, "native_rva": 37008, "fallback_rva": 33408, "resume_rva": 7458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 2]`.

original_span: `0fc8c1e808`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff2ffff`
native_hex: `0fc8c1e808e9888cffff`

## Record 1106

R2 — aha894x.sys. Addresses: `{"entry_rva": 7579, "guard_rva": 37024, "native_rva": 37152, "fallback_rva": 33440, "resume_rva": 7589}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 3]`.

original_span: `0fc889038b8618010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff1ffff`
native_hex: `0fc889038b8618010000e9768cffff`

## Record 1107

R2 — aha894x.sys. Addresses: `{"entry_rva": 7595, "guard_rva": 37168, "native_rva": 37296, "fallback_rva": 33472, "resume_rva": 7600}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 4]`.

original_span: `0fc8894304`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff1ffff`
native_hex: `0fc8894304e9f68bffff`

## Record 1108

R2 — aha894x.sys. Addresses: `{"entry_rva": 9639, "guard_rva": 37312, "native_rva": 37440, "fallback_rva": 33504, "resume_rva": 9644}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 5]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff0ffff`
native_hex: `0fc88b4b18e96293ffff`

## Record 1109

R2 — aha894x.sys. Addresses: `{"entry_rva": 9658, "guard_rva": 37456, "native_rva": 37584, "fallback_rva": 33536, "resume_rva": 9663}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 6]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff0ffff`
native_hex: `0fc88b4b18e9e592ffff`

## Record 1110

R2 — aha894x.sys. Addresses: `{"entry_rva": 9678, "guard_rva": 37600, "native_rva": 37728, "fallback_rva": 33568, "resume_rva": 9683}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 7]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfefffff`
native_hex: `0fc88b4b18e96992ffff`

## Record 1111

R2 — aha894x.sys. Addresses: `{"entry_rva": 9698, "guard_rva": 37744, "native_rva": 37872, "fallback_rva": 33600, "resume_rva": 9703}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 8]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fefffff`
native_hex: `0fc88b4b18e9ed91ffff`

## Record 1112

R2 — aha894x.sys. Addresses: `{"entry_rva": 10283, "guard_rva": 37888, "native_rva": 38016, "fallback_rva": 33632, "resume_rva": 10288}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 9]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffeeffff`
native_hex: `0fc88b4b18e9a693ffff`

## Record 1113

R2 — aha894x.sys. Addresses: `{"entry_rva": 10302, "guard_rva": 38032, "native_rva": 38160, "fallback_rva": 33664, "resume_rva": 10307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 10]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98feeffff`
native_hex: `0fc88b4b18e92993ffff`

## Record 1114

R2 — aha894x.sys. Addresses: `{"entry_rva": 10322, "guard_rva": 38176, "native_rva": 38304, "fallback_rva": 33696, "resume_rva": 10327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 11]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91feeffff`
native_hex: `0fc88b4b18e9ad92ffff`

## Record 1115

R2 — aha894x.sys. Addresses: `{"entry_rva": 10901, "guard_rva": 38320, "native_rva": 38448, "fallback_rva": 33728, "resume_rva": 10906}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 12]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afedffff`
native_hex: `0fc88b5318e96094ffff`

## Record 1116

R2 — aha894x.sys. Addresses: `{"entry_rva": 10920, "guard_rva": 38464, "native_rva": 38592, "fallback_rva": 33760, "resume_rva": 10925}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 13]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fedffff`
native_hex: `0fc88b5318e9e393ffff`

## Record 1117

R2 — aha894x.sys. Addresses: `{"entry_rva": 10940, "guard_rva": 38608, "native_rva": 38736, "fallback_rva": 33792, "resume_rva": 10945}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 14]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfecffff`
native_hex: `0fc88b5318e96793ffff`

## Record 1118

R2 — aha894x.sys. Addresses: `{"entry_rva": 10960, "guard_rva": 38752, "native_rva": 38880, "fallback_rva": 33824, "resume_rva": 10965}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 15]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fecffff`
native_hex: `0fc88b5318e9eb92ffff`

## Record 1119

R2 — aha894x.sys. Addresses: `{"entry_rva": 12130, "guard_rva": 38896, "native_rva": 39024, "fallback_rva": 33856, "resume_rva": 12135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 16]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efebffff`
native_hex: `0fc88b4b18e9ed96ffff`

## Record 1120

R2 — aha894x.sys. Addresses: `{"entry_rva": 12149, "guard_rva": 39040, "native_rva": 39168, "fallback_rva": 33888, "resume_rva": 12154}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 17]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97febffff`
native_hex: `0fc88b4b18e97096ffff`

## Record 1121

R2 — aha894x.sys. Addresses: `{"entry_rva": 12169, "guard_rva": 39184, "native_rva": 39312, "fallback_rva": 33920, "resume_rva": 12174}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 18]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90febffff`
native_hex: `0fc88b4b18e9f495ffff`

## Record 1122

R2 — aha894x.sys. Addresses: `{"entry_rva": 12189, "guard_rva": 39328, "native_rva": 39456, "fallback_rva": 33952, "resume_rva": 12194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 19]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99feaffff`
native_hex: `0fc88b4b18e97895ffff`

## Record 1123

R2 — aha894x.sys. Addresses: `{"entry_rva": 12687, "guard_rva": 39472, "native_rva": 39600, "fallback_rva": 33984, "resume_rva": 12692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 20]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92feaffff`
native_hex: `0fc88b4b18e9da96ffff`

## Record 1124

R2 — aha894x.sys. Addresses: `{"entry_rva": 12706, "guard_rva": 39616, "native_rva": 39744, "fallback_rva": 34016, "resume_rva": 12711}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 21]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe9ffff`
native_hex: `0fc88b4b18e95d96ffff`

## Record 1125

R2 — aha894x.sys. Addresses: `{"entry_rva": 12726, "guard_rva": 39760, "native_rva": 39888, "fallback_rva": 34048, "resume_rva": 12731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 22]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe9ffff`
native_hex: `0fc88b4b18e9e195ffff`

## Record 1126

R2 — aha894x.sys. Addresses: `{"entry_rva": 12746, "guard_rva": 39904, "native_rva": 40032, "fallback_rva": 34080, "resume_rva": 12751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 23]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe8ffff`
native_hex: `0fc88b4b18e96595ffff`

## Record 1127

R2 — aha894x.sys. Addresses: `{"entry_rva": 13699, "guard_rva": 40048, "native_rva": 40176, "fallback_rva": 34112, "resume_rva": 13704}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 24]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe8ffff`
native_hex: `0fc88b4b18e98e98ffff`

## Record 1128

R2 — aha894x.sys. Addresses: `{"entry_rva": 22091, "guard_rva": 40192, "native_rva": 40320, "fallback_rva": 34144, "resume_rva": 22099}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 25]`.

original_span: `0fc88b8efc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe7ffff`
native_hex: `0fc88b8efc000000e9c6b8ffff`

## Record 1129

R2 — aha894x.sys. Addresses: `{"entry_rva": 23458, "guard_rva": 40336, "native_rva": 40464, "fallback_rva": 34176, "resume_rva": 23463}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 26]`.

original_span: `0fc8c1e80a`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe7ffff`
native_hex: `0fc8c1e80ae98dbdffff`

## Record 1130

R2 — aha894x.sys. Addresses: `{"entry_rva": 23476, "guard_rva": 40480, "native_rva": 40608, "fallback_rva": 34208, "resume_rva": 23481}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 27]`.

original_span: `0fc88b5508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe7ffff`
native_hex: `0fc88b5508e90fbdffff`

## Record 1131

R2 — aha894x.sys. Addresses: `{"entry_rva": 23668, "guard_rva": 40624, "native_rva": 40752, "fallback_rva": 34240, "resume_rva": 23673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 28]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe6ffff`
native_hex: `0fc8c1e80ce93fbdffff`

## Record 1132

R2 — aha894x.sys. Addresses: `{"entry_rva": 23725, "guard_rva": 40768, "native_rva": 40896, "fallback_rva": 34272, "resume_rva": 23730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 29]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe6ffff`
native_hex: `0fc8c1e80ce9e8bcffff`

## Record 1133

R2 — aha894x.sys. Addresses: `{"entry_rva": 23806, "guard_rva": 40912, "native_rva": 41040, "fallback_rva": 34304, "resume_rva": 23811}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 30]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe5ffff`
native_hex: `0fc8c1e80ce9a9bcffff`

## Record 1134

R2 — aha894x.sys. Addresses: `{"entry_rva": 23839, "guard_rva": 41056, "native_rva": 41184, "fallback_rva": 34336, "resume_rva": 23844}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 31]`.

original_span: `0fc8c1e80c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe5ffff`
native_hex: `0fc8c1e80ce93abcffff`

## Record 1135

R2 — aha894x.sys. Addresses: `{"entry_rva": 24037, "guard_rva": 41200, "native_rva": 41328, "fallback_rva": 34368, "resume_rva": 24042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 32]`.

original_span: `0fc8c1e80a`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe4ffff`
native_hex: `0fc8c1e80ae970bcffff`

## Record 1136

R2 — aha894x.sys. Addresses: `{"entry_rva": 24056, "guard_rva": 41344, "native_rva": 41472, "fallback_rva": 34400, "resume_rva": 24061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 33]`.

original_span: `0fc8c1e804`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe4ffff`
native_hex: `0fc8c1e804e9f3bbffff`

## Record 1137

R2 — aha894x.sys. Addresses: `{"entry_rva": 24097, "guard_rva": 41488, "native_rva": 41616, "fallback_rva": 34432, "resume_rva": 24102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 34]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe4ffff`
native_hex: `0fc8c1e810e98cbbffff`

## Record 1138

R2 — aha894x.sys. Addresses: `{"entry_rva": 24144, "guard_rva": 41632, "native_rva": 41760, "fallback_rva": 34464, "resume_rva": 24149}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 35]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe3ffff`
native_hex: `0fc8c1e810e92bbbffff`

## Record 1139

R2 — aha894x.sys. Addresses: `{"entry_rva": 24492, "guard_rva": 41776, "native_rva": 41904, "fallback_rva": 34496, "resume_rva": 24497}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 36]`.

original_span: `0fc88945c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe3ffff`
native_hex: `0fc88945c4e9f7bbffff`

## Record 1140

R2 — aha894x.sys. Addresses: `{"entry_rva": 24506, "guard_rva": 41920, "native_rva": 42048, "fallback_rva": 34528, "resume_rva": 24511}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 37]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe2ffff`
native_hex: `0fc88945c8e975bbffff`

## Record 1141

R2 — aha894x.sys. Addresses: `{"entry_rva": 24520, "guard_rva": 42064, "native_rva": 42192, "fallback_rva": 34560, "resume_rva": 24525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 38]`.

original_span: `0fc88945cc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe2ffff`
native_hex: `0fc88945cce9f3baffff`

## Record 1142

R2 — aha894x.sys. Addresses: `{"entry_rva": 24534, "guard_rva": 42208, "native_rva": 42336, "fallback_rva": 34592, "resume_rva": 24541}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 39]`.

original_span: `0fc88bd08b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe1ffff`
native_hex: `0fc88bd08b4710e971baffff`

## Record 1143

R2 — aha894x.sys. Addresses: `{"entry_rva": 24550, "guard_rva": 42352, "native_rva": 42480, "fallback_rva": 34624, "resume_rva": 24555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 40]`.

original_span: `0fc88945d4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe1ffff`
native_hex: `0fc88945d4e9f1b9ffff`

## Record 1144

R2 — aha894x.sys. Addresses: `{"entry_rva": 24564, "guard_rva": 42496, "native_rva": 42624, "fallback_rva": 34656, "resume_rva": 24569}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 41]`.

original_span: `0fc88945d8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe0ffff`
native_hex: `0fc88945d8e96fb9ffff`

## Record 1145

R2 — aha894x.sys. Addresses: `{"entry_rva": 24578, "guard_rva": 42640, "native_rva": 42768, "fallback_rva": 34688, "resume_rva": 24583}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 42]`.

original_span: `0fc88945dc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe0ffff`
native_hex: `0fc88945dce9edb8ffff`

## Record 1146

R2 — aha894x.sys. Addresses: `{"entry_rva": 24592, "guard_rva": 42784, "native_rva": 42912, "fallback_rva": 34720, "resume_rva": 24597}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 43]`.

original_span: `0fc88945e0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe0ffff`
native_hex: `0fc88945e0e96bb8ffff`

## Record 1147

R2 — aha894x.sys. Addresses: `{"entry_rva": 24606, "guard_rva": 42928, "native_rva": 43056, "fallback_rva": 34752, "resume_rva": 24611}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 44]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdfffff`
native_hex: `0fc88b7b18e9e9b7ffff`

## Record 1148

R2 — aha894x.sys. Addresses: `{"entry_rva": 24809, "guard_rva": 43072, "native_rva": 43200, "fallback_rva": 34784, "resume_rva": 24814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 45]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdfffff`
native_hex: `0fc88b4b18e924b8ffff`

## Record 1149

R2 — aha894x.sys. Addresses: `{"entry_rva": 24828, "guard_rva": 43216, "native_rva": 43344, "fallback_rva": 34816, "resume_rva": 24833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 46]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdeffff`
native_hex: `0fc88b4b18e9a7b7ffff`

## Record 1150

R2 — aha894x.sys. Addresses: `{"entry_rva": 24848, "guard_rva": 43360, "native_rva": 43488, "fallback_rva": 34848, "resume_rva": 24853}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 47]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdeffff`
native_hex: `0fc88b4b18e92bb7ffff`

## Record 1151

R2 — aha894x.sys. Addresses: `{"entry_rva": 24868, "guard_rva": 43504, "native_rva": 43632, "fallback_rva": 34880, "resume_rva": 24873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 48]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efddffff`
native_hex: `0fc88b4b18e9afb6ffff`

## Record 1152

R2 — aha894x.sys. Addresses: `{"entry_rva": 25007, "guard_rva": 43648, "native_rva": 43776, "fallback_rva": 34912, "resume_rva": 25014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 49]`.

original_span: `0fc88bd08b4704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fddffff`
native_hex: `0fc88bd08b4704e9aab6ffff`

## Record 1153

R2 — aha894x.sys. Addresses: `{"entry_rva": 25020, "guard_rva": 43792, "native_rva": 43920, "fallback_rva": 34944, "resume_rva": 25025}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 50]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fddffff`
native_hex: `0fc88945c8e927b6ffff`

## Record 1154

R2 — aha894x.sys. Addresses: `{"entry_rva": 25034, "guard_rva": 43936, "native_rva": 44064, "fallback_rva": 34976, "resume_rva": 25039}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 51]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdcffff`
native_hex: `0fc88b470ce9a5b5ffff`

## Record 1155

R2 — aha894x.sys. Addresses: `{"entry_rva": 25045, "guard_rva": 44080, "native_rva": 44208, "fallback_rva": 35008, "resume_rva": 25050}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 52]`.

original_span: `0fc88b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdcffff`
native_hex: `0fc88b4710e920b5ffff`

## Record 1156

R2 — aha894x.sys. Addresses: `{"entry_rva": 25056, "guard_rva": 44224, "native_rva": 44352, "fallback_rva": 35040, "resume_rva": 25061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 53]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdbffff`
native_hex: `0fc88b7b18e99bb4ffff`

## Record 1157

R2 — aha894x.sys. Addresses: `{"entry_rva": 25183, "guard_rva": 44368, "native_rva": 44496, "fallback_rva": 35072, "resume_rva": 25188}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 54]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdbffff`
native_hex: `0fc88b5318e98ab4ffff`

## Record 1158

R2 — aha894x.sys. Addresses: `{"entry_rva": 25202, "guard_rva": 44512, "native_rva": 44640, "fallback_rva": 35104, "resume_rva": 25207}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 55]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdaffff`
native_hex: `0fc88b5318e90db4ffff`

## Record 1159

R2 — aha894x.sys. Addresses: `{"entry_rva": 25222, "guard_rva": 44656, "native_rva": 44784, "fallback_rva": 35136, "resume_rva": 25227}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 56]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdaffff`
native_hex: `0fc88b5318e991b3ffff`

## Record 1160

R2 — aha894x.sys. Addresses: `{"entry_rva": 25242, "guard_rva": 44800, "native_rva": 44928, "fallback_rva": 35168, "resume_rva": 25247}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 57]`.

original_span: `0fc88b5318`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd9ffff`
native_hex: `0fc88b5318e915b3ffff`

## Record 1161

R2 — aha894x.sys. Addresses: `{"entry_rva": 25876, "guard_rva": 44944, "native_rva": 45072, "fallback_rva": 35200, "resume_rva": 25881}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 58]`.

original_span: `0fc88945c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd9ffff`
native_hex: `0fc88945c4e9ffb4ffff`

## Record 1162

R2 — aha894x.sys. Addresses: `{"entry_rva": 25890, "guard_rva": 45088, "native_rva": 45216, "fallback_rva": 35232, "resume_rva": 25895}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 59]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd9ffff`
native_hex: `0fc88945c8e97db4ffff`

## Record 1163

R2 — aha894x.sys. Addresses: `{"entry_rva": 25904, "guard_rva": 45232, "native_rva": 45360, "fallback_rva": 35264, "resume_rva": 25909}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 60]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd8ffff`
native_hex: `0fc88b470ce9fbb3ffff`

## Record 1164

R2 — aha894x.sys. Addresses: `{"entry_rva": 25915, "guard_rva": 45376, "native_rva": 45504, "fallback_rva": 35296, "resume_rva": 25920}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 61]`.

original_span: `0fc88945d0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd8ffff`
native_hex: `0fc88945d0e976b3ffff`

## Record 1165

R2 — aha894x.sys. Addresses: `{"entry_rva": 25929, "guard_rva": 45520, "native_rva": 45648, "fallback_rva": 35328, "resume_rva": 25934}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 62]`.

original_span: `0fc88b45c4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd7ffff`
native_hex: `0fc88b45c4e9f4b2ffff`

## Record 1166

R2 — aha894x.sys. Addresses: `{"entry_rva": 26022, "guard_rva": 45664, "native_rva": 45792, "fallback_rva": 35360, "resume_rva": 26027}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 63]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd7ffff`
native_hex: `0fc88b4b18e9c1b2ffff`

## Record 1167

R2 — aha894x.sys. Addresses: `{"entry_rva": 26041, "guard_rva": 45808, "native_rva": 45936, "fallback_rva": 35392, "resume_rva": 26046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 64]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd6ffff`
native_hex: `0fc88b4b18e944b2ffff`

## Record 1168

R2 — aha894x.sys. Addresses: `{"entry_rva": 26061, "guard_rva": 45952, "native_rva": 46080, "fallback_rva": 35424, "resume_rva": 26066}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 65]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd6ffff`
native_hex: `0fc88b4b18e9c8b1ffff`

## Record 1169

R2 — aha894x.sys. Addresses: `{"entry_rva": 26269, "guard_rva": 46096, "native_rva": 46224, "fallback_rva": 35456, "resume_rva": 26276}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 66]`.

original_span: `0fc88bd08b4704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd6ffff`
native_hex: `0fc88bd08b4704e908b2ffff`

## Record 1170

R2 — aha894x.sys. Addresses: `{"entry_rva": 26282, "guard_rva": 46240, "native_rva": 46368, "fallback_rva": 35488, "resume_rva": 26287}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 67]`.

original_span: `0fc88945c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd5ffff`
native_hex: `0fc88945c8e985b1ffff`

## Record 1171

R2 — aha894x.sys. Addresses: `{"entry_rva": 26296, "guard_rva": 46384, "native_rva": 46512, "fallback_rva": 35520, "resume_rva": 26301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 68]`.

original_span: `0fc88b470c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd5ffff`
native_hex: `0fc88b470ce903b1ffff`

## Record 1172

R2 — aha894x.sys. Addresses: `{"entry_rva": 26307, "guard_rva": 46528, "native_rva": 46656, "fallback_rva": 35552, "resume_rva": 26312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 69]`.

original_span: `0fc88b4710`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd4ffff`
native_hex: `0fc88b4710e97eb0ffff`

## Record 1173

R2 — aha894x.sys. Addresses: `{"entry_rva": 26318, "guard_rva": 46672, "native_rva": 46800, "fallback_rva": 35584, "resume_rva": 26323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 70]`.

original_span: `0fc88945d4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd4ffff`
native_hex: `0fc88945d4e9f9afffff`

## Record 1174

R2 — aha894x.sys. Addresses: `{"entry_rva": 26394, "guard_rva": 46816, "native_rva": 46944, "fallback_rva": 35616, "resume_rva": 26399}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 71]`.

original_span: `0fc88b7b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd3ffff`
native_hex: `0fc88b7b18e9b5afffff`

## Record 1175

R2 — aha894x.sys. Addresses: `{"entry_rva": 26454, "guard_rva": 46960, "native_rva": 47088, "fallback_rva": 35648, "resume_rva": 26459}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 72]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd3ffff`
native_hex: `0fc88b4b18e961afffff`

## Record 1176

R2 — aha894x.sys. Addresses: `{"entry_rva": 26473, "guard_rva": 47104, "native_rva": 47232, "fallback_rva": 35680, "resume_rva": 26478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 73]`.

original_span: `0fc88b4b18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd2ffff`
native_hex: `0fc88b4b18e9e4aeffff`

## Record 1177

R2 — aha894x.sys. Addresses: `{"entry_rva": 28162, "guard_rva": 47248, "native_rva": 47376, "fallback_rva": 35712, "resume_rva": 28167}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "sites", 74]`.

original_span: `0fc85f5e5b`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd2ffff`
native_hex: `0fc85f5e5be9edb4ffff`

## Record 1178

R2 — aha894x.sys. Addresses: `{"rva": 1484}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 0]`.

original_span: `0fc8c1e804`
fallback_hex: `9c86e0c1c01086e09dc1e804e98083ffff`

## Record 1179

R2 — aha894x.sys. Addresses: `{"rva": 2550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 1]`.

original_span: `0fc88b4e14`
fallback_hex: `9c86e0c1c01086e09d8b4e14e98a87ffff`

## Record 1180

R2 — aha894x.sys. Addresses: `{"rva": 7453}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 2]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e9919affff`

## Record 1181

R2 — aha894x.sys. Addresses: `{"rva": 7579}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 3]`.

original_span: `0fc889038b8618010000`
fallback_hex: `9c86e0c1c01086e09d89038b8618010000e9ef9affff`

## Record 1182

R2 — aha894x.sys. Addresses: `{"rva": 7595}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 4]`.

original_span: `0fc8894304`
fallback_hex: `9c86e0c1c01086e09d894304e9df9affff`

## Record 1183

R2 — aha894x.sys. Addresses: `{"rva": 9639}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 5]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9bba2ffff`

## Record 1184

R2 — aha894x.sys. Addresses: `{"rva": 9658}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 6]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9aea2ffff`

## Record 1185

R2 — aha894x.sys. Addresses: `{"rva": 9678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 7]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9a2a2ffff`

## Record 1186

R2 — aha894x.sys. Addresses: `{"rva": 9698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 8]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e996a2ffff`

## Record 1187

R2 — aha894x.sys. Addresses: `{"rva": 10283}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 9]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9bfa4ffff`

## Record 1188

R2 — aha894x.sys. Addresses: `{"rva": 10302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 10]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9b2a4ffff`

## Record 1189

R2 — aha894x.sys. Addresses: `{"rva": 10322}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 11]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9a6a4ffff`

## Record 1190

R2 — aha894x.sys. Addresses: `{"rva": 10901}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 12]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9c9a6ffff`

## Record 1191

R2 — aha894x.sys. Addresses: `{"rva": 10920}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 13]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9bca6ffff`

## Record 1192

R2 — aha894x.sys. Addresses: `{"rva": 10940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 14]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9b0a6ffff`

## Record 1193

R2 — aha894x.sys. Addresses: `{"rva": 10960}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 15]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e9a4a6ffff`

## Record 1194

R2 — aha894x.sys. Addresses: `{"rva": 12130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 16]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e916abffff`

## Record 1195

R2 — aha894x.sys. Addresses: `{"rva": 12149}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 17]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e909abffff`

## Record 1196

R2 — aha894x.sys. Addresses: `{"rva": 12169}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 18]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fdaaffff`

## Record 1197

R2 — aha894x.sys. Addresses: `{"rva": 12189}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 19]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9f1aaffff`

## Record 1198

R2 — aha894x.sys. Addresses: `{"rva": 12687}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 20]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9c3acffff`

## Record 1199

R2 — aha894x.sys. Addresses: `{"rva": 12706}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 21]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9b6acffff`

## Record 1200

R2 — aha894x.sys. Addresses: `{"rva": 12726}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 22]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9aaacffff`

## Record 1201

R2 — aha894x.sys. Addresses: `{"rva": 12746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 23]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e99eacffff`

## Record 1202

R2 — aha894x.sys. Addresses: `{"rva": 13699}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 24]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e937b0ffff`

## Record 1203

R2 — aha894x.sys. Addresses: `{"rva": 22091}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 25]`.

original_span: `0fc88b8efc000000`
fallback_hex: `9c86e0c1c01086e09d8b8efc000000e9dfd0ffff`

## Record 1204

R2 — aha894x.sys. Addresses: `{"rva": 23458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 26]`.

original_span: `0fc8c1e80a`
fallback_hex: `9c86e0c1c01086e09dc1e80ae916d6ffff`

## Record 1205

R2 — aha894x.sys. Addresses: `{"rva": 23476}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 27]`.

original_span: `0fc88b5508`
fallback_hex: `9c86e0c1c01086e09d8b5508e908d6ffff`

## Record 1206

R2 — aha894x.sys. Addresses: `{"rva": 23668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 28]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9a8d6ffff`

## Record 1207

R2 — aha894x.sys. Addresses: `{"rva": 23725}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 29]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9c1d6ffff`

## Record 1208

R2 — aha894x.sys. Addresses: `{"rva": 23806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 30]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9f2d6ffff`

## Record 1209

R2 — aha894x.sys. Addresses: `{"rva": 23839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 31]`.

original_span: `0fc8c1e80c`
fallback_hex: `9c86e0c1c01086e09dc1e80ce9f3d6ffff`

## Record 1210

R2 — aha894x.sys. Addresses: `{"rva": 24037}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 32]`.

original_span: `0fc8c1e80a`
fallback_hex: `9c86e0c1c01086e09dc1e80ae999d7ffff`

## Record 1211

R2 — aha894x.sys. Addresses: `{"rva": 24056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 33]`.

original_span: `0fc8c1e804`
fallback_hex: `9c86e0c1c01086e09dc1e804e98cd7ffff`

## Record 1212

R2 — aha894x.sys. Addresses: `{"rva": 24097}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 34]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e995d7ffff`

## Record 1213

R2 — aha894x.sys. Addresses: `{"rva": 24144}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 35]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9a4d7ffff`

## Record 1214

R2 — aha894x.sys. Addresses: `{"rva": 24492}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 36]`.

original_span: `0fc88945c4`
fallback_hex: `9c86e0c1c01086e09d8945c4e9e0d8ffff`

## Record 1215

R2 — aha894x.sys. Addresses: `{"rva": 24506}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 37]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e9ced8ffff`

## Record 1216

R2 — aha894x.sys. Addresses: `{"rva": 24520}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 38]`.

original_span: `0fc88945cc`
fallback_hex: `9c86e0c1c01086e09d8945cce9bcd8ffff`

## Record 1217

R2 — aha894x.sys. Addresses: `{"rva": 24534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 39]`.

original_span: `0fc88bd08b4710`
fallback_hex: `9c86e0c1c01086e09d8bd08b4710e9aad8ffff`

## Record 1218

R2 — aha894x.sys. Addresses: `{"rva": 24550}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 40]`.

original_span: `0fc88945d4`
fallback_hex: `9c86e0c1c01086e09d8945d4e99ad8ffff`

## Record 1219

R2 — aha894x.sys. Addresses: `{"rva": 24564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 41]`.

original_span: `0fc88945d8`
fallback_hex: `9c86e0c1c01086e09d8945d8e988d8ffff`

## Record 1220

R2 — aha894x.sys. Addresses: `{"rva": 24578}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 42]`.

original_span: `0fc88945dc`
fallback_hex: `9c86e0c1c01086e09d8945dce976d8ffff`

## Record 1221

R2 — aha894x.sys. Addresses: `{"rva": 24592}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 43]`.

original_span: `0fc88945e0`
fallback_hex: `9c86e0c1c01086e09d8945e0e964d8ffff`

## Record 1222

R2 — aha894x.sys. Addresses: `{"rva": 24606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 44]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e952d8ffff`

## Record 1223

R2 — aha894x.sys. Addresses: `{"rva": 24809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 45]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fdd8ffff`

## Record 1224

R2 — aha894x.sys. Addresses: `{"rva": 24828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 46]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9f0d8ffff`

## Record 1225

R2 — aha894x.sys. Addresses: `{"rva": 24848}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 47]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9e4d8ffff`

## Record 1226

R2 — aha894x.sys. Addresses: `{"rva": 24868}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 48]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9d8d8ffff`

## Record 1227

R2 — aha894x.sys. Addresses: `{"rva": 25007}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 49]`.

original_span: `0fc88bd08b4704`
fallback_hex: `9c86e0c1c01086e09d8bd08b4704e943d9ffff`

## Record 1228

R2 — aha894x.sys. Addresses: `{"rva": 25020}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 50]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e930d9ffff`

## Record 1229

R2 — aha894x.sys. Addresses: `{"rva": 25034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 51]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce91ed9ffff`

## Record 1230

R2 — aha894x.sys. Addresses: `{"rva": 25045}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 52]`.

original_span: `0fc88b4710`
fallback_hex: `9c86e0c1c01086e09d8b4710e909d9ffff`

## Record 1231

R2 — aha894x.sys. Addresses: `{"rva": 25056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 53]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e9f4d8ffff`

## Record 1232

R2 — aha894x.sys. Addresses: `{"rva": 25183}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 54]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e953d9ffff`

## Record 1233

R2 — aha894x.sys. Addresses: `{"rva": 25202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 55]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e946d9ffff`

## Record 1234

R2 — aha894x.sys. Addresses: `{"rva": 25222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 56]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e93ad9ffff`

## Record 1235

R2 — aha894x.sys. Addresses: `{"rva": 25242}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 57]`.

original_span: `0fc88b5318`
fallback_hex: `9c86e0c1c01086e09d8b5318e92ed9ffff`

## Record 1236

R2 — aha894x.sys. Addresses: `{"rva": 25876}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 58]`.

original_span: `0fc88945c4`
fallback_hex: `9c86e0c1c01086e09d8945c4e988dbffff`

## Record 1237

R2 — aha894x.sys. Addresses: `{"rva": 25890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 59]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e976dbffff`

## Record 1238

R2 — aha894x.sys. Addresses: `{"rva": 25904}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 60]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce964dbffff`

## Record 1239

R2 — aha894x.sys. Addresses: `{"rva": 25915}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 61]`.

original_span: `0fc88945d0`
fallback_hex: `9c86e0c1c01086e09d8945d0e94fdbffff`

## Record 1240

R2 — aha894x.sys. Addresses: `{"rva": 25929}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 62]`.

original_span: `0fc88b45c4`
fallback_hex: `9c86e0c1c01086e09d8b45c4e93ddbffff`

## Record 1241

R2 — aha894x.sys. Addresses: `{"rva": 26022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 63]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e97adbffff`

## Record 1242

R2 — aha894x.sys. Addresses: `{"rva": 26041}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 64]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e96ddbffff`

## Record 1243

R2 — aha894x.sys. Addresses: `{"rva": 26061}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 65]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e961dbffff`

## Record 1244

R2 — aha894x.sys. Addresses: `{"rva": 26269}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 66]`.

original_span: `0fc88bd08b4704`
fallback_hex: `9c86e0c1c01086e09d8bd08b4704e911dcffff`

## Record 1245

R2 — aha894x.sys. Addresses: `{"rva": 26282}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 67]`.

original_span: `0fc88945c8`
fallback_hex: `9c86e0c1c01086e09d8945c8e9fedbffff`

## Record 1246

R2 — aha894x.sys. Addresses: `{"rva": 26296}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 68]`.

original_span: `0fc88b470c`
fallback_hex: `9c86e0c1c01086e09d8b470ce9ecdbffff`

## Record 1247

R2 — aha894x.sys. Addresses: `{"rva": 26307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 69]`.

original_span: `0fc88b4710`
fallback_hex: `9c86e0c1c01086e09d8b4710e9d7dbffff`

## Record 1248

R2 — aha894x.sys. Addresses: `{"rva": 26318}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 70]`.

original_span: `0fc88945d4`
fallback_hex: `9c86e0c1c01086e09d8945d4e9c2dbffff`

## Record 1249

R2 — aha894x.sys. Addresses: `{"rva": 26394}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 71]`.

original_span: `0fc88b7b18`
fallback_hex: `9c86e0c1c01086e09d8b7b18e9eedbffff`

## Record 1250

R2 — aha894x.sys. Addresses: `{"rva": 26454}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 72]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e90adcffff`

## Record 1251

R2 — aha894x.sys. Addresses: `{"rva": 26473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 73]`.

original_span: `0fc88b4b18`
fallback_hex: `9c86e0c1c01086e09d8b4b18e9fddbffff`

## Record 1252

R2 — aha894x.sys. Addresses: `{"rva": 28162}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[19, "new_changes", 74]`.

original_span: `0fc85f5e5b`
fallback_hex: `9c86e0c1c01086e09d5f5e5be976e2ffff`

## Record 1253

R2 — sonydcam.sys. Addresses: `{"entry_rva": 2991, "guard_rva": 22240, "native_rva": 22368, "fallback_rva": 21504, "resume_rva": 2996}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[20, "sites", 0]`.

original_span: `0fc88b7dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bffcffff`
native_hex: `0fc88b7dfce94ab4ffff`

## Record 1254

R2 — sonydcam.sys. Addresses: `{"rva": 2991}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[20, "new_changes", 0]`.

original_span: `0fc88b7dfc`
fallback_hex: `9c86e0c1c01086e09d8b7dfce9a3b7ffff`

## Record 1255

R2 — tilynx.sys. Addresses: `{"entry_rva": 1121, "guard_rva": 26096, "native_rva": 26224, "fallback_rva": 25168, "resume_rva": 1129}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 0]`.

original_span: `0fc88b8e28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fffbffff`
native_hex: `0fc88b8e28010000e9ec9dffff`

## Record 1256

R2 — tilynx.sys. Addresses: `{"entry_rva": 1147, "guard_rva": 26240, "native_rva": 26368, "fallback_rva": 25200, "resume_rva": 1155}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 1]`.

original_span: `0fc88b8e28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ffbffff`
native_hex: `0fc88b8e28010000e9769dffff`

## Record 1257

R2 — tilynx.sys. Addresses: `{"entry_rva": 3738, "guard_rva": 26384, "native_rva": 26512, "fallback_rva": 25232, "resume_rva": 3743}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 2]`.

original_span: `0fc88b4f18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ffbffff`
native_hex: `0fc88b4f18e905a7ffff`

## Record 1258

R2 — tilynx.sys. Addresses: `{"entry_rva": 9467, "guard_rva": 26528, "native_rva": 26656, "fallback_rva": 25264, "resume_rva": 9474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 3]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9affaffff`
native_hex: `0fc889068b4604e9d6bcffff`

## Record 1259

R2 — tilynx.sys. Addresses: `{"entry_rva": 9480, "guard_rva": 26672, "native_rva": 26800, "fallback_rva": 25296, "resume_rva": 9485}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 4]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ffaffff`
native_hex: `0fc8894604e953bcffff`

## Record 1260

R2 — tilynx.sys. Addresses: `{"entry_rva": 9494, "guard_rva": 26816, "native_rva": 26944, "fallback_rva": 25328, "resume_rva": 9499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 5]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff9ffff`
native_hex: `0fc8894608e9d1bbffff`

## Record 1261

R2 — tilynx.sys. Addresses: `{"entry_rva": 9562, "guard_rva": 26960, "native_rva": 27088, "fallback_rva": 25360, "resume_rva": 9567}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 6]`.

original_span: `0fc88b4df8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff9ffff`
native_hex: `0fc88b4df8e985bbffff`

## Record 1262

R2 — tilynx.sys. Addresses: `{"entry_rva": 9739, "guard_rva": 27104, "native_rva": 27232, "fallback_rva": 25392, "resume_rva": 9744}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 7]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff8ffff`
native_hex: `0fc889460ce9a6bbffff`

## Record 1263

R2 — tilynx.sys. Addresses: `{"entry_rva": 10310, "guard_rva": 27248, "native_rva": 27376, "fallback_rva": 25424, "resume_rva": 10315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 8]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff8ffff`
native_hex: `0fc889460ce951bdffff`

## Record 1264

R2 — tilynx.sys. Addresses: `{"entry_rva": 21151, "guard_rva": 27392, "native_rva": 27520, "fallback_rva": 25456, "resume_rva": 21159}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "sites", 9]`.

original_span: `0fc8398644010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff8ffff`
native_hex: `0fc8398644010000e91ae7ffff`

## Record 1265

R2 — tilynx.sys. Addresses: `{"rva": 1121}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 0]`.

original_span: `0fc88b8e28010000`
fallback_hex: `9c86e0c1c01086e09d8b8e28010000e905a2ffff`

## Record 1266

R2 — tilynx.sys. Addresses: `{"rva": 1147}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 1]`.

original_span: `0fc88b8e28010000`
fallback_hex: `9c86e0c1c01086e09d8b8e28010000e9ffa1ffff`

## Record 1267

R2 — tilynx.sys. Addresses: `{"rva": 3738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 2]`.

original_span: `0fc88b4f18`
fallback_hex: `9c86e0c1c01086e09d8b4f18e9feabffff`

## Record 1268

R2 — tilynx.sys. Addresses: `{"rva": 9467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 3]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e93fc2ffff`

## Record 1269

R2 — tilynx.sys. Addresses: `{"rva": 9480}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 4]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e92cc2ffff`

## Record 1270

R2 — tilynx.sys. Addresses: `{"rva": 9494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 5]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e91ac2ffff`

## Record 1271

R2 — tilynx.sys. Addresses: `{"rva": 9562}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 6]`.

original_span: `0fc88b4df8`
fallback_hex: `9c86e0c1c01086e09d8b4df8e93ec2ffff`

## Record 1272

R2 — tilynx.sys. Addresses: `{"rva": 9739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 7]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce9cfc2ffff`

## Record 1273

R2 — tilynx.sys. Addresses: `{"rva": 10310}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 8]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce9eac4ffff`

## Record 1274

R2 — tilynx.sys. Addresses: `{"rva": 21151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[21, "new_changes", 9]`.

original_span: `0fc8398644010000`
fallback_hex: `9c86e0c1c01086e09d398644010000e923efffff`

## Record 1275

R2 — pca200e.sys. Addresses: `{"entry_rva": 8712, "guard_rva": 32576, "native_rva": 32704, "fallback_rva": 31392, "resume_rva": 8720}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 0]`.

original_span: `0fc88986bc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fffaffff`
native_hex: `0fc88986bc000000e943a2ffff`

## Record 1276

R2 — pca200e.sys. Addresses: `{"entry_rva": 8732, "guard_rva": 32720, "native_rva": 32848, "fallback_rva": 31424, "resume_rva": 8740}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 1]`.

original_span: `0fc88986c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ffaffff`
native_hex: `0fc88986c8000000e9c7a1ffff`

## Record 1277

R2 — pca200e.sys. Addresses: `{"entry_rva": 8749, "guard_rva": 32864, "native_rva": 32992, "fallback_rva": 31456, "resume_rva": 8756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 2]`.

original_span: `0fc88bf88b413c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ffaffff`
native_hex: `0fc88bf88b413ce948a1ffff`

## Record 1278

R2 — pca200e.sys. Addresses: `{"entry_rva": 8762, "guard_rva": 33008, "native_rva": 33136, "fallback_rva": 31488, "resume_rva": 8769}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 3]`.

original_span: `0fc88bd88b4140`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff9ffff`
native_hex: `0fc88bd88b4140e9c5a0ffff`

## Record 1279

R2 — pca200e.sys. Addresses: `{"entry_rva": 8775, "guard_rva": 33152, "native_rva": 33280, "fallback_rva": 31520, "resume_rva": 8782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 4]`.

original_span: `0fc88bd08b4144`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff9ffff`
native_hex: `0fc88bd08b4144e942a0ffff`

## Record 1280

R2 — pca200e.sys. Addresses: `{"entry_rva": 8788, "guard_rva": 33296, "native_rva": 33424, "fallback_rva": 31552, "resume_rva": 8794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 5]`.

original_span: `0fc803fb03f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff8ffff`
native_hex: `0fc803fb03f8e9bf9fffff`

## Record 1281

R2 — pca200e.sys. Addresses: `{"entry_rva": 8814, "guard_rva": 33440, "native_rva": 33568, "fallback_rva": 31584, "resume_rva": 8819}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 6]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff8ffff`
native_hex: `0fc88945fce9499fffff`

## Record 1282

R2 — pca200e.sys. Addresses: `{"entry_rva": 8831, "guard_rva": 33584, "native_rva": 33712, "fallback_rva": 31616, "resume_rva": 8841}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 7]`.

original_span: `0fc88bd08b81c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff7ffff`
native_hex: `0fc88bd08b81c8000000e9ca9effff`

## Record 1283

R2 — pca200e.sys. Addresses: `{"entry_rva": 8847, "guard_rva": 33728, "native_rva": 33856, "fallback_rva": 31648, "resume_rva": 8857}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 8]`.

original_span: `0fc88bf88b81cc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff7ffff`
native_hex: `0fc88bf88b81cc000000e94a9effff`

## Record 1284

R2 — pca200e.sys. Addresses: `{"entry_rva": 8863, "guard_rva": 33872, "native_rva": 34000, "fallback_rva": 31680, "resume_rva": 8873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 9]`.

original_span: `0fc88bd88b81d0000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff7ffff`
native_hex: `0fc88bd88b81d0000000e9ca9dffff`

## Record 1285

R2 — pca200e.sys. Addresses: `{"entry_rva": 8879, "guard_rva": 34016, "native_rva": 34144, "fallback_rva": 31712, "resume_rva": 8887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "sites", 10]`.

original_span: `0fc88b8ed8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff6ffff`
native_hex: `0fc88b8ed8000000e94a9dffff`

## Record 1286

R2 — pca200e.sys. Addresses: `{"rva": 8712}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 0]`.

original_span: `0fc88986bc000000`
fallback_hex: `9c86e0c1c01086e09d8986bc000000e95ca7ffff`

## Record 1287

R2 — pca200e.sys. Addresses: `{"rva": 8732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 1]`.

original_span: `0fc88986c8000000`
fallback_hex: `9c86e0c1c01086e09d8986c8000000e950a7ffff`

## Record 1288

R2 — pca200e.sys. Addresses: `{"rva": 8749}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 2]`.

original_span: `0fc88bf88b413c`
fallback_hex: `9c86e0c1c01086e09d8bf88b413ce941a7ffff`

## Record 1289

R2 — pca200e.sys. Addresses: `{"rva": 8762}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 3]`.

original_span: `0fc88bd88b4140`
fallback_hex: `9c86e0c1c01086e09d8bd88b4140e92ea7ffff`

## Record 1290

R2 — pca200e.sys. Addresses: `{"rva": 8775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 4]`.

original_span: `0fc88bd08b4144`
fallback_hex: `9c86e0c1c01086e09d8bd08b4144e91ba7ffff`

## Record 1291

R2 — pca200e.sys. Addresses: `{"rva": 8788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 5]`.

original_span: `0fc803fb03f8`
fallback_hex: `9c86e0c1c01086e09d03fb03f8e908a7ffff`

## Record 1292

R2 — pca200e.sys. Addresses: `{"rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 6]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce902a7ffff`

## Record 1293

R2 — pca200e.sys. Addresses: `{"rva": 8831}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 7]`.

original_span: `0fc88bd08b81c8000000`
fallback_hex: `9c86e0c1c01086e09d8bd08b81c8000000e9f3a6ffff`

## Record 1294

R2 — pca200e.sys. Addresses: `{"rva": 8847}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 8]`.

original_span: `0fc88bf88b81cc000000`
fallback_hex: `9c86e0c1c01086e09d8bf88b81cc000000e9e3a6ffff`

## Record 1295

R2 — pca200e.sys. Addresses: `{"rva": 8863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 9]`.

original_span: `0fc88bd88b81d0000000`
fallback_hex: `9c86e0c1c01086e09d8bd88b81d0000000e9d3a6ffff`

## Record 1296

R2 — pca200e.sys. Addresses: `{"rva": 8879}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[22, "new_changes", 10]`.

original_span: `0fc88b8ed8000000`
fallback_hex: `9c86e0c1c01086e09d8b8ed8000000e9c3a6ffff`

## Record 1297

R2 — ddraw.dll. Addresses: `{"entry_rva": 50969, "guard_rva": 327680, "native_rva": 327808, "fallback_rva": 315392, "resume_rva": 50974}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[23, "sites", 0]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcfffff`
native_hex: `0fca83c604e994c6fbff`

## Record 1298

R2 — ddraw.dll. Addresses: `{"entry_rva": 51005, "guard_rva": 327824, "native_rva": 327952, "fallback_rva": 315424, "resume_rva": 51010}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[23, "sites", 1]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fcfffff`
native_hex: `0fca83c604e928c6fbff`

## Record 1299

R2 — ddraw.dll. Addresses: `{"rva": 50969}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[23, "new_changes", 0]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e90df7fbff`

## Record 1300

R2 — ddraw.dll. Addresses: `{"rva": 51005}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[23, "new_changes", 1]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e911f7fbff`

## Record 1301

R2 — qdv.dll. Addresses: `{"entry_rva": 63722, "guard_rva": 675840, "native_rva": 675968, "fallback_rva": 667648, "resume_rva": 63727}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 0]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdfffff`
native_hex: `0fc8c1e810e965a8f6ff`

## Record 1302

R2 — qdv.dll. Addresses: `{"entry_rva": 63868, "guard_rva": 675984, "native_rva": 676112, "fallback_rva": 667680, "resume_rva": 63873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 1]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdfffff`
native_hex: `0fc80f6ec8e967a8f6ff`

## Record 1303

R2 — qdv.dll. Addresses: `{"entry_rva": 91452, "guard_rva": 676128, "native_rva": 676256, "fallback_rva": 667712, "resume_rva": 91457}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 2]`.

original_span: `0fcb8b550c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdeffff`
native_hex: `0fcb8b550ce99713f7ff`

## Record 1304

R2 — qdv.dll. Addresses: `{"entry_rva": 91473, "guard_rva": 676272, "native_rva": 676400, "fallback_rva": 667744, "resume_rva": 91478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 3]`.

original_span: `0fca0f6ec3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdeffff`
native_hex: `0fca0f6ec3e91c13f7ff`

## Record 1305

R2 — qdv.dll. Addresses: `{"entry_rva": 92462, "guard_rva": 676416, "native_rva": 676544, "fallback_rva": 667776, "resume_rva": 92467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 4]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfddffff`
native_hex: `0fc80f6ec8e96916f7ff`

## Record 1306

R2 — qdv.dll. Addresses: `{"entry_rva": 109246, "guard_rva": 676560, "native_rva": 676688, "fallback_rva": 667808, "resume_rva": 109251}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 5]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fddffff`
native_hex: `0fc8c1e810e96957f7ff`

## Record 1307

R2 — qdv.dll. Addresses: `{"entry_rva": 109392, "guard_rva": 676704, "native_rva": 676832, "fallback_rva": 667840, "resume_rva": 109397}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 6]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffdcffff`
native_hex: `0fc80f6ec8e96b57f7ff`

## Record 1308

R2 — qdv.dll. Addresses: `{"entry_rva": 132255, "guard_rva": 676848, "native_rva": 676976, "fallback_rva": 667872, "resume_rva": 132260}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 7]`.

original_span: `0fc9894b04`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fdcffff`
native_hex: `0fc9894b04e92ab0f7ff`

## Record 1309

R2 — qdv.dll. Addresses: `{"entry_rva": 132329, "guard_rva": 676992, "native_rva": 677120, "fallback_rva": 667904, "resume_rva": 132334}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 8]`.

original_span: `0fc9894b10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fdcffff`
native_hex: `0fc9894b10e9e4aff7ff`

## Record 1310

R2 — qdv.dll. Addresses: `{"entry_rva": 132403, "guard_rva": 677136, "native_rva": 677264, "fallback_rva": 667936, "resume_rva": 132408}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 9]`.

original_span: `0fc9894b20`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdbffff`
native_hex: `0fc9894b20e99eaff7ff`

## Record 1311

R2 — qdv.dll. Addresses: `{"entry_rva": 132477, "guard_rva": 677280, "native_rva": 677408, "fallback_rva": 667968, "resume_rva": 132482}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 10]`.

original_span: `0fc9894b2c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdbffff`
native_hex: `0fc9894b2ce958aff7ff`

## Record 1312

R2 — qdv.dll. Addresses: `{"entry_rva": 132551, "guard_rva": 677424, "native_rva": 677552, "fallback_rva": 668000, "resume_rva": 132556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 11]`.

original_span: `0fc9894b3c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdaffff`
native_hex: `0fc9894b3ce912aff7ff`

## Record 1313

R2 — qdv.dll. Addresses: `{"entry_rva": 132625, "guard_rva": 677568, "native_rva": 677696, "fallback_rva": 668032, "resume_rva": 132630}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 12]`.

original_span: `0fc9894b44`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdaffff`
native_hex: `0fc9894b44e9ccaef7ff`

## Record 1314

R2 — qdv.dll. Addresses: `{"entry_rva": 133398, "guard_rva": 677712, "native_rva": 677840, "fallback_rva": 668064, "resume_rva": 133403}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 13]`.

original_span: `0fca0f6ee2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd9ffff`
native_hex: `0fca0f6ee2e941b1f7ff`

## Record 1315

R2 — qdv.dll. Addresses: `{"entry_rva": 133772, "guard_rva": 677856, "native_rva": 677984, "fallback_rva": 668096, "resume_rva": 133777}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 14]`.

original_span: `0fc966890f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd9ffff`
native_hex: `0fc966890fe927b2f7ff`

## Record 1316

R2 — qdv.dll. Addresses: `{"entry_rva": 133881, "guard_rva": 678000, "native_rva": 678128, "fallback_rva": 668128, "resume_rva": 133886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 15]`.

original_span: `0fca668917`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd9ffff`
native_hex: `0fca668917e904b2f7ff`

## Record 1317

R2 — qdv.dll. Addresses: `{"entry_rva": 133971, "guard_rva": 678144, "native_rva": 678272, "fallback_rva": 668160, "resume_rva": 133976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "sites", 16]`.

original_span: `0fce668937`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd8ffff`
native_hex: `0fce668937e9ceb1f7ff`

## Record 1318

R2 — qdv.dll. Addresses: `{"rva": 63722}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 0]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9dec8f6ff`

## Record 1319

R2 — qdv.dll. Addresses: `{"rva": 63868}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 1]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e950c9f6ff`

## Record 1320

R2 — qdv.dll. Addresses: `{"rva": 91452}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 2]`.

original_span: `0fcb8b550c`
fallback_hex: `9c86fbc1c31086fb9d8b550ce9f034f7ff`

## Record 1321

R2 — qdv.dll. Addresses: `{"rva": 91473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 3]`.

original_span: `0fca0f6ec3`
fallback_hex: `9c86f2c1c21086f29d0f6ec3e9e534f7ff`

## Record 1322

R2 — qdv.dll. Addresses: `{"rva": 92462}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 4]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9a238f7ff`

## Record 1323

R2 — qdv.dll. Addresses: `{"rva": 109246}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 5]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9127af7ff`

## Record 1324

R2 — qdv.dll. Addresses: `{"rva": 109392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 6]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9847af7ff`

## Record 1325

R2 — qdv.dll. Addresses: `{"rva": 132255}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 7]`.

original_span: `0fc9894b04`
fallback_hex: `9c86e9c1c11086e99d894b04e9b3d3f7ff`

## Record 1326

R2 — qdv.dll. Addresses: `{"rva": 132329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 8]`.

original_span: `0fc9894b10`
fallback_hex: `9c86e9c1c11086e99d894b10e9ddd3f7ff`

## Record 1327

R2 — qdv.dll. Addresses: `{"rva": 132403}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 9]`.

original_span: `0fc9894b20`
fallback_hex: `9c86e9c1c11086e99d894b20e907d4f7ff`

## Record 1328

R2 — qdv.dll. Addresses: `{"rva": 132477}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 10]`.

original_span: `0fc9894b2c`
fallback_hex: `9c86e9c1c11086e99d894b2ce931d4f7ff`

## Record 1329

R2 — qdv.dll. Addresses: `{"rva": 132551}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 11]`.

original_span: `0fc9894b3c`
fallback_hex: `9c86e9c1c11086e99d894b3ce95bd4f7ff`

## Record 1330

R2 — qdv.dll. Addresses: `{"rva": 132625}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 12]`.

original_span: `0fc9894b44`
fallback_hex: `9c86e9c1c11086e99d894b44e985d4f7ff`

## Record 1331

R2 — qdv.dll. Addresses: `{"rva": 133398}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 13]`.

original_span: `0fca0f6ee2`
fallback_hex: `9c86f2c1c21086f29d0f6ee2e96ad7f7ff`

## Record 1332

R2 — qdv.dll. Addresses: `{"rva": 133772}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 14]`.

original_span: `0fc966890f`
fallback_hex: `9c86e9c1c11086e99d66890fe9c0d8f7ff`

## Record 1333

R2 — qdv.dll. Addresses: `{"rva": 133881}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 15]`.

original_span: `0fca668917`
fallback_hex: `9c86f2c1c21086f29d668917e90dd9f7ff`

## Record 1334

R2 — qdv.dll. Addresses: `{"rva": 133971}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[24, "new_changes", 16]`.

original_span: `0fce668937`
fallback_hex: `9c5089f086e0c1c01086e089c6589d668937e941d9f7ff`

## Record 1335

R2 — qdvd.dll. Addresses: `{"entry_rva": 230344, "guard_rva": 294912, "native_rva": 295040, "fallback_rva": 282624, "resume_rva": 230349}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[25, "sites", 0]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcfffff`
native_hex: `0fc8894508e94303ffff`

## Record 1336

R2 — qdvd.dll. Addresses: `{"entry_rva": 230363, "guard_rva": 295056, "native_rva": 295184, "fallback_rva": 282656, "resume_rva": 230368}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[25, "sites", 1]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fcfffff`
native_hex: `0fc8c1e810e9c602ffff`

## Record 1337

R2 — qdvd.dll. Addresses: `{"rva": 230344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[25, "new_changes", 0]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9bc33ffff`

## Record 1338

R2 — qdvd.dll. Addresses: `{"rva": 230363}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[25, "new_changes", 1]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9af33ffff`

## Record 1339

R2 — quartz.dll. Addresses: `{"entry_rva": 449096, "guard_rva": 1003520, "native_rva": 1003648, "fallback_rva": 962560, "resume_rva": 449101}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 0]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99f5fffff`
native_hex: `0fc90f7e0fe9c389f7ff`

## Record 1340

R2 — quartz.dll. Addresses: `{"entry_rva": 449120, "guard_rva": 1003664, "native_rva": 1003792, "fallback_rva": 962592, "resume_rva": 449125}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 1]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92f5fffff`
native_hex: `0fca0f7e13e94b89f7ff`

## Record 1341

R2 — quartz.dll. Addresses: `{"entry_rva": 449219, "guard_rva": 1003808, "native_rva": 1003936, "fallback_rva": 962624, "resume_rva": 449224}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 2]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bf5effff`
native_hex: `0fc90f7e0fe91e89f7ff`

## Record 1342

R2 — quartz.dll. Addresses: `{"entry_rva": 449240, "guard_rva": 1003952, "native_rva": 1004080, "fallback_rva": 962656, "resume_rva": 449245}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 3]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94f5effff`
native_hex: `0fca0f7e13e9a388f7ff`

## Record 1343

R2 — quartz.dll. Addresses: `{"entry_rva": 449339, "guard_rva": 1004096, "native_rva": 1004224, "fallback_rva": 962688, "resume_rva": 449344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 4]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9df5dffff`
native_hex: `0fc90f7e0fe97688f7ff`

## Record 1344

R2 — quartz.dll. Addresses: `{"entry_rva": 449360, "guard_rva": 1004240, "native_rva": 1004368, "fallback_rva": 962720, "resume_rva": 449365}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 5]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96f5dffff`
native_hex: `0fca0f7e13e9fb87f7ff`

## Record 1345

R2 — quartz.dll. Addresses: `{"entry_rva": 449455, "guard_rva": 1004384, "native_rva": 1004512, "fallback_rva": 962752, "resume_rva": 449460}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 6]`.

original_span: `0fc90f7eea`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ff5cffff`
native_hex: `0fc90f7eeae9ca87f7ff`

## Record 1346

R2 — quartz.dll. Addresses: `{"entry_rva": 449463, "guard_rva": 1004528, "native_rva": 1004656, "fallback_rva": 962784, "resume_rva": 449468}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "sites", 7]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98f5cffff`
native_hex: `0fca0f7e13e94287f7ff`

## Record 1347

R2 — quartz.dll. Addresses: `{"rva": 449096}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 0]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe93c2af8ff`

## Record 1348

R2 — quartz.dll. Addresses: `{"rva": 449120}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 1]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9342af8ff`

## Record 1349

R2 — quartz.dll. Addresses: `{"rva": 449219}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 2]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe9772af8ff`

## Record 1350

R2 — quartz.dll. Addresses: `{"rva": 449240}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 3]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e96c2af8ff`

## Record 1351

R2 — quartz.dll. Addresses: `{"rva": 449339}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 4]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe9af2af8ff`

## Record 1352

R2 — quartz.dll. Addresses: `{"rva": 449360}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 5]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9a42af8ff`

## Record 1353

R2 — quartz.dll. Addresses: `{"rva": 449455}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 6]`.

original_span: `0fc90f7eea`
fallback_hex: `9c86e9c1c11086e99d0f7eeae9e32af8ff`

## Record 1354

R2 — quartz.dll. Addresses: `{"rva": 449463}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[26, "new_changes", 7]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9cb2af8ff`

## Record 1355

R2 — wbemcomn.dll. Addresses: `{"entry_rva": 126225, "guard_rva": 872448, "native_rva": 872576, "fallback_rva": 856064, "resume_rva": 126231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[27, "sites", 0]`.

original_span: `f00fc10133c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fbfffff`
native_hex: `f00fc10133c0e98c9cf4ff`

## Record 1356

R2 — wbemcomn.dll. Addresses: `{"rva": 126225}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[27, "new_changes", 0]`.

original_span: `f00fc10133c0`
fallback_hex: `f0010133c0e90dddf4ff`

## Record 1945

R3 — not identified in this record. Addresses: `{"address": "0x4388"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 1, "instructions", 0]`.

instruction: `mov ecx, dword ptr [esp + 4]`
bytes: `8b4c2404`

## Record 1946

R3 — not identified in this record. Addresses: `{"address": "0x438c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 1, "instructions", 1]`.

instruction: `mov eax, dword ptr [esp + 8]`
bytes: `8b442408`

## Record 1947

R3 — not identified in this record. Addresses: `{"address": "0x4390"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 1, "instructions", 2]`.

instruction: `xchg dword ptr [ecx], eax`
bytes: `8701`

## Record 1948

R3 — not identified in this record. Addresses: `{"address": "0x4392"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 1, "instructions", 3]`.

instruction: `ret 8`
bytes: `c20800`

## Record 2205

R3 — neom.drv. Addresses: `{"entry_rva": 2462, "guard_rva": 9312, "native_rva": 9440, "fallback_rva": 9451, "resume_rva": 2468}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 0]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9a0e4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9b9e4ffff`

## Record 2206

R3 — neom.drv. Addresses: `{"entry_rva": 2494, "guard_rva": 9476, "native_rva": 9604, "fallback_rva": 9615, "resume_rva": 2500}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 1]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de91ce4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae935e4ffff`

## Record 2207

R3 — neom.drv. Addresses: `{"entry_rva": 2526, "guard_rva": 9640, "native_rva": 9768, "fallback_rva": 9779, "resume_rva": 2532}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 2]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de998e3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9b1e3ffff`

## Record 2208

R3 — neom.drv. Addresses: `{"entry_rva": 2558, "guard_rva": 9804, "native_rva": 9932, "fallback_rva": 9943, "resume_rva": 2564}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 3]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de914e3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae92de3ffff`

## Record 2209

R3 — neom.drv. Addresses: `{"entry_rva": 2590, "guard_rva": 9968, "native_rva": 10096, "fallback_rva": 10107, "resume_rva": 2596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 4]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de990e2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9a9e2ffff`

## Record 2210

R3 — neom.drv. Addresses: `{"entry_rva": 2622, "guard_rva": 10132, "native_rva": 10260, "fallback_rva": 10271, "resume_rva": 2628}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 5]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de90ce2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae925e2ffff`

## Record 2211

R3 — neom.drv. Addresses: `{"entry_rva": 2654, "guard_rva": 10296, "native_rva": 10424, "fallback_rva": 10435, "resume_rva": 2660}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 6]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de988e1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9a1e1ffff`

## Record 2212

R3 — neom.drv. Addresses: `{"entry_rva": 2686, "guard_rva": 10460, "native_rva": 10588, "fallback_rva": 10599, "resume_rva": 2692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 7]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de904e1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae91de1ffff`

## Record 2213

R3 — neom.drv. Addresses: `{"entry_rva": 2718, "guard_rva": 10624, "native_rva": 10752, "fallback_rva": 10763, "resume_rva": 2724}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 8]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de980e0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae999e0ffff`

## Record 2214

R3 — neom.drv. Addresses: `{"entry_rva": 2750, "guard_rva": 10788, "native_rva": 10916, "fallback_rva": 10927, "resume_rva": 2756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 9]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9fcdfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae915e0ffff`

## Record 2215

R3 — neom.drv. Addresses: `{"entry_rva": 2782, "guard_rva": 10952, "native_rva": 11080, "fallback_rva": 11091, "resume_rva": 2788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 10]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de978dfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae991dfffff`

## Record 2216

R3 — neom.drv. Addresses: `{"entry_rva": 2814, "guard_rva": 11116, "native_rva": 11244, "fallback_rva": 11255, "resume_rva": 2820}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 11]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9f4deffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae90ddfffff`

## Record 2217

R3 — neom.drv. Addresses: `{"entry_rva": 2846, "guard_rva": 11280, "native_rva": 11408, "fallback_rva": 11419, "resume_rva": 2852}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 12]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de970deffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae989deffff`

## Record 2218

R3 — neom.drv. Addresses: `{"entry_rva": 2878, "guard_rva": 11444, "native_rva": 11572, "fallback_rva": 11583, "resume_rva": 2884}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 13]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9ecddffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae905deffff`

## Record 2219

R3 — neom.drv. Addresses: `{"entry_rva": 2910, "guard_rva": 11608, "native_rva": 11736, "fallback_rva": 11747, "resume_rva": 2916}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 14]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de968ddffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae981ddffff`

## Record 2220

R3 — neom.drv. Addresses: `{"entry_rva": 2942, "guard_rva": 11772, "native_rva": 11900, "fallback_rva": 11911, "resume_rva": 2948}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 15]`.

original_span: `0fc80ac50fca`
fallback_hex: `9c86e0c1c01086e09d0ac59c86f2c1c21086f29de9e4dcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80ac50fcae9fddcffff`

## Record 2221

R3 — neom.drv. Addresses: `{"entry_rva": 2980, "guard_rva": 11936, "native_rva": 12064, "fallback_rva": 12075, "resume_rva": 2986}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 16]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e96ddcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e97fdcffff`

## Record 2222

R3 — neom.drv. Addresses: `{"entry_rva": 2986, "guard_rva": 12096, "native_rva": 12224, "fallback_rva": 12235, "resume_rva": 2992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 17]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d3dbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e5dbffff`

## Record 2223

R3 — neom.drv. Addresses: `{"entry_rva": 3016, "guard_rva": 12256, "native_rva": 12384, "fallback_rva": 12395, "resume_rva": 3022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 18]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e951dbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e963dbffff`

## Record 2224

R3 — neom.drv. Addresses: `{"entry_rva": 3022, "guard_rva": 12416, "native_rva": 12544, "fallback_rva": 12555, "resume_rva": 3028}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 19]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b7daffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c9daffff`

## Record 2225

R3 — neom.drv. Addresses: `{"entry_rva": 3052, "guard_rva": 12576, "native_rva": 12704, "fallback_rva": 12715, "resume_rva": 3058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 20]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e935daffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e947daffff`

## Record 2226

R3 — neom.drv. Addresses: `{"entry_rva": 3058, "guard_rva": 12736, "native_rva": 12864, "fallback_rva": 12875, "resume_rva": 3064}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 21]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99bd9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9add9ffff`

## Record 2227

R3 — neom.drv. Addresses: `{"entry_rva": 3088, "guard_rva": 12896, "native_rva": 13024, "fallback_rva": 13035, "resume_rva": 3094}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 22]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e919d9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e92bd9ffff`

## Record 2228

R3 — neom.drv. Addresses: `{"entry_rva": 3094, "guard_rva": 13056, "native_rva": 13184, "fallback_rva": 13195, "resume_rva": 3100}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 23]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97fd8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e991d8ffff`

## Record 2229

R3 — neom.drv. Addresses: `{"entry_rva": 3124, "guard_rva": 13216, "native_rva": 13344, "fallback_rva": 13355, "resume_rva": 3130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 24]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9fdd7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e90fd8ffff`

## Record 2230

R3 — neom.drv. Addresses: `{"entry_rva": 3130, "guard_rva": 13376, "native_rva": 13504, "fallback_rva": 13515, "resume_rva": 3136}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 25]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e963d7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e975d7ffff`

## Record 2231

R3 — neom.drv. Addresses: `{"entry_rva": 3160, "guard_rva": 13536, "native_rva": 13664, "fallback_rva": 13675, "resume_rva": 3166}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 26]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9e1d6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9f3d6ffff`

## Record 2232

R3 — neom.drv. Addresses: `{"entry_rva": 3166, "guard_rva": 13696, "native_rva": 13824, "fallback_rva": 13835, "resume_rva": 3172}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 27]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e947d6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e959d6ffff`

## Record 2233

R3 — neom.drv. Addresses: `{"entry_rva": 3196, "guard_rva": 13856, "native_rva": 13984, "fallback_rva": 13995, "resume_rva": 3202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 28]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9c5d5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9d7d5ffff`

## Record 2234

R3 — neom.drv. Addresses: `{"entry_rva": 3202, "guard_rva": 14016, "native_rva": 14144, "fallback_rva": 14155, "resume_rva": 3208}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 29]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92bd5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93dd5ffff`

## Record 2235

R3 — neom.drv. Addresses: `{"entry_rva": 3232, "guard_rva": 14176, "native_rva": 14304, "fallback_rva": 14315, "resume_rva": 3238}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 30]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9a9d4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9bbd4ffff`

## Record 2236

R3 — neom.drv. Addresses: `{"entry_rva": 3238, "guard_rva": 14336, "native_rva": 14464, "fallback_rva": 14475, "resume_rva": 3244}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 31]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90fd4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e921d4ffff`

## Record 2237

R3 — neom.drv. Addresses: `{"entry_rva": 3268, "guard_rva": 14496, "native_rva": 14624, "fallback_rva": 14635, "resume_rva": 3274}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 32]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e98dd3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e99fd3ffff`

## Record 2238

R3 — neom.drv. Addresses: `{"entry_rva": 3274, "guard_rva": 14656, "native_rva": 14784, "fallback_rva": 14795, "resume_rva": 3280}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 33]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f3d2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e905d3ffff`

## Record 2239

R3 — neom.drv. Addresses: `{"entry_rva": 3304, "guard_rva": 14816, "native_rva": 14944, "fallback_rva": 14955, "resume_rva": 3310}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 34]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e971d2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e983d2ffff`

## Record 2240

R3 — neom.drv. Addresses: `{"entry_rva": 3310, "guard_rva": 14976, "native_rva": 15104, "fallback_rva": 15115, "resume_rva": 3316}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 35]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d7d1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e9d1ffff`

## Record 2241

R3 — neom.drv. Addresses: `{"entry_rva": 3340, "guard_rva": 15136, "native_rva": 15264, "fallback_rva": 15275, "resume_rva": 3346}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 36]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e955d1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e967d1ffff`

## Record 2242

R3 — neom.drv. Addresses: `{"entry_rva": 3346, "guard_rva": 15296, "native_rva": 15424, "fallback_rva": 15435, "resume_rva": 3352}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 37]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bbd0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cdd0ffff`

## Record 2243

R3 — neom.drv. Addresses: `{"entry_rva": 3376, "guard_rva": 15456, "native_rva": 15584, "fallback_rva": 15595, "resume_rva": 3382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 38]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e939d0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e94bd0ffff`

## Record 2244

R3 — neom.drv. Addresses: `{"entry_rva": 3382, "guard_rva": 15616, "native_rva": 15744, "fallback_rva": 15755, "resume_rva": 3388}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 39]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99fcfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b1cfffff`

## Record 2245

R3 — neom.drv. Addresses: `{"entry_rva": 3412, "guard_rva": 15776, "native_rva": 15904, "fallback_rva": 15915, "resume_rva": 3418}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 40]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e91dcfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e92fcfffff`

## Record 2246

R3 — neom.drv. Addresses: `{"entry_rva": 3418, "guard_rva": 15936, "native_rva": 16064, "fallback_rva": 16075, "resume_rva": 3424}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 41]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e983ceffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e995ceffff`

## Record 2247

R3 — neom.drv. Addresses: `{"entry_rva": 3448, "guard_rva": 16096, "native_rva": 16224, "fallback_rva": 16235, "resume_rva": 3454}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 42]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e901ceffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e913ceffff`

## Record 2248

R3 — neom.drv. Addresses: `{"entry_rva": 3454, "guard_rva": 16256, "native_rva": 16384, "fallback_rva": 16395, "resume_rva": 3460}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 43]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e967cdffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e979cdffff`

## Record 2249

R3 — neom.drv. Addresses: `{"entry_rva": 3484, "guard_rva": 16416, "native_rva": 16544, "fallback_rva": 16555, "resume_rva": 3490}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 44]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9e5ccffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9f7ccffff`

## Record 2250

R3 — neom.drv. Addresses: `{"entry_rva": 3490, "guard_rva": 16576, "native_rva": 16704, "fallback_rva": 16715, "resume_rva": 3496}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 45]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94bccffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95dccffff`

## Record 2251

R3 — neom.drv. Addresses: `{"entry_rva": 3520, "guard_rva": 16736, "native_rva": 16864, "fallback_rva": 16875, "resume_rva": 3526}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 46]`.

original_span: `0fc8d1ea0ac5`
fallback_hex: `9c86e0c1c01086e09dd1ea0ac5e9c9cbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc8d1ea0ac5e9dbcbffff`

## Record 2252

R3 — neom.drv. Addresses: `{"entry_rva": 3526, "guard_rva": 16896, "native_rva": 17024, "fallback_rva": 17035, "resume_rva": 3532}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 47]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92fcbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e941cbffff`

## Record 2253

R3 — neom.drv. Addresses: `{"entry_rva": 3561, "guard_rva": 17056, "native_rva": 17184, "fallback_rva": 17194, "resume_rva": 3566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 48]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9b3caffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9c4caffff`

## Record 2254

R3 — neom.drv. Addresses: `{"entry_rva": 3568, "guard_rva": 17212, "native_rva": 17340, "fallback_rva": 17351, "resume_rva": 3574}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 49]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91dcaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92fcaffff`

## Record 2255

R3 — neom.drv. Addresses: `{"entry_rva": 3597, "guard_rva": 17372, "native_rva": 17500, "fallback_rva": 17510, "resume_rva": 3602}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 50]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e99bc9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9acc9ffff`

## Record 2256

R3 — neom.drv. Addresses: `{"entry_rva": 3604, "guard_rva": 17528, "native_rva": 17656, "fallback_rva": 17667, "resume_rva": 3610}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 51]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e905c9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e917c9ffff`

## Record 2257

R3 — neom.drv. Addresses: `{"entry_rva": 3633, "guard_rva": 17688, "native_rva": 17816, "fallback_rva": 17826, "resume_rva": 3638}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 52]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e983c8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e994c8ffff`

## Record 2258

R3 — neom.drv. Addresses: `{"entry_rva": 3640, "guard_rva": 17844, "native_rva": 17972, "fallback_rva": 17983, "resume_rva": 3646}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 53]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9edc7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ffc7ffff`

## Record 2259

R3 — neom.drv. Addresses: `{"entry_rva": 3669, "guard_rva": 18004, "native_rva": 18132, "fallback_rva": 18142, "resume_rva": 3674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 54]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e96bc7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e97cc7ffff`

## Record 2260

R3 — neom.drv. Addresses: `{"entry_rva": 3676, "guard_rva": 18160, "native_rva": 18288, "fallback_rva": 18299, "resume_rva": 3682}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 55]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d5c6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e7c6ffff`

## Record 2261

R3 — neom.drv. Addresses: `{"entry_rva": 3705, "guard_rva": 18320, "native_rva": 18448, "fallback_rva": 18458, "resume_rva": 3710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 56]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e953c6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e964c6ffff`

## Record 2262

R3 — neom.drv. Addresses: `{"entry_rva": 3712, "guard_rva": 18476, "native_rva": 18604, "fallback_rva": 18615, "resume_rva": 3718}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 57]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bdc5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cfc5ffff`

## Record 2263

R3 — neom.drv. Addresses: `{"entry_rva": 3741, "guard_rva": 18636, "native_rva": 18764, "fallback_rva": 18774, "resume_rva": 3746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 58]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e93bc5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e94cc5ffff`

## Record 2264

R3 — neom.drv. Addresses: `{"entry_rva": 3748, "guard_rva": 18792, "native_rva": 18920, "fallback_rva": 18931, "resume_rva": 3754}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 59]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a5c4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b7c4ffff`

## Record 2265

R3 — neom.drv. Addresses: `{"entry_rva": 3777, "guard_rva": 18952, "native_rva": 19080, "fallback_rva": 19090, "resume_rva": 3782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 60]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e923c4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e934c4ffff`

## Record 2266

R3 — neom.drv. Addresses: `{"entry_rva": 3784, "guard_rva": 19108, "native_rva": 19236, "fallback_rva": 19247, "resume_rva": 3790}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 61]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98dc3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99fc3ffff`

## Record 2267

R3 — neom.drv. Addresses: `{"entry_rva": 3813, "guard_rva": 19268, "native_rva": 19396, "fallback_rva": 19406, "resume_rva": 3818}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 62]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e90bc3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e91cc3ffff`

## Record 2268

R3 — neom.drv. Addresses: `{"entry_rva": 3820, "guard_rva": 19424, "native_rva": 19552, "fallback_rva": 19563, "resume_rva": 3826}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 63]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e975c2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e987c2ffff`

## Record 2269

R3 — neom.drv. Addresses: `{"entry_rva": 3849, "guard_rva": 19584, "native_rva": 19712, "fallback_rva": 19722, "resume_rva": 3854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 64]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9f3c1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e904c2ffff`

## Record 2270

R3 — neom.drv. Addresses: `{"entry_rva": 3856, "guard_rva": 19740, "native_rva": 19868, "fallback_rva": 19879, "resume_rva": 3862}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 65]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95dc1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96fc1ffff`

## Record 2271

R3 — neom.drv. Addresses: `{"entry_rva": 3885, "guard_rva": 19900, "native_rva": 20028, "fallback_rva": 20038, "resume_rva": 3890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 66]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9dbc0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9ecc0ffff`

## Record 2272

R3 — neom.drv. Addresses: `{"entry_rva": 3892, "guard_rva": 20056, "native_rva": 20184, "fallback_rva": 20195, "resume_rva": 3898}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 67]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e945c0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e957c0ffff`

## Record 2273

R3 — neom.drv. Addresses: `{"entry_rva": 3921, "guard_rva": 20216, "native_rva": 20344, "fallback_rva": 20354, "resume_rva": 3926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 68]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9c3bfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9d4bfffff`

## Record 2274

R3 — neom.drv. Addresses: `{"entry_rva": 3928, "guard_rva": 20372, "native_rva": 20500, "fallback_rva": 20511, "resume_rva": 3934}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 69]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92dbfffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fbfffff`

## Record 2275

R3 — neom.drv. Addresses: `{"entry_rva": 3957, "guard_rva": 20532, "native_rva": 20660, "fallback_rva": 20670, "resume_rva": 3962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 70]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e9abbeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9bcbeffff`

## Record 2276

R3 — neom.drv. Addresses: `{"entry_rva": 3964, "guard_rva": 20688, "native_rva": 20816, "fallback_rva": 20827, "resume_rva": 3970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 71]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915beffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927beffff`

## Record 2277

R3 — neom.drv. Addresses: `{"entry_rva": 3993, "guard_rva": 20848, "native_rva": 20976, "fallback_rva": 20986, "resume_rva": 3998}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 72]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e993bdffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e9a4bdffff`

## Record 2278

R3 — neom.drv. Addresses: `{"entry_rva": 4000, "guard_rva": 21004, "native_rva": 21132, "fallback_rva": 21143, "resume_rva": 4006}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 73]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fdbcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fbdffff`

## Record 2279

R3 — neom.drv. Addresses: `{"entry_rva": 4029, "guard_rva": 21164, "native_rva": 21292, "fallback_rva": 21302, "resume_rva": 4034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 74]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e97bbcffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e98cbcffff`

## Record 2280

R3 — neom.drv. Addresses: `{"entry_rva": 4036, "guard_rva": 21320, "native_rva": 21448, "fallback_rva": 21459, "resume_rva": 4042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 75]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5bbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7bbffff`

## Record 2281

R3 — neom.drv. Addresses: `{"entry_rva": 4065, "guard_rva": 21480, "native_rva": 21608, "fallback_rva": 21618, "resume_rva": 4070}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 76]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e963bbffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e974bbffff`

## Record 2282

R3 — neom.drv. Addresses: `{"entry_rva": 4072, "guard_rva": 21636, "native_rva": 21764, "fallback_rva": 21775, "resume_rva": 4078}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 77]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cdbaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfbaffff`

## Record 2283

R3 — neom.drv. Addresses: `{"entry_rva": 4101, "guard_rva": 21796, "native_rva": 21924, "fallback_rva": 21934, "resume_rva": 4106}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 78]`.

original_span: `0fc8c1ea02`
fallback_hex: `9c86e0c1c01086e09dc1ea02e94bbaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea02e95cbaffff`

## Record 2284

R3 — neom.drv. Addresses: `{"entry_rva": 4108, "guard_rva": 21952, "native_rva": 22080, "fallback_rva": 22091, "resume_rva": 4114}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 79]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5b9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7b9ffff`

## Record 2285

R3 — neom.drv. Addresses: `{"entry_rva": 4145, "guard_rva": 22112, "native_rva": 22240, "fallback_rva": 22250, "resume_rva": 4150}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 80]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e93bb9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e94cb9ffff`

## Record 2286

R3 — neom.drv. Addresses: `{"entry_rva": 4152, "guard_rva": 22268, "native_rva": 22396, "fallback_rva": 22407, "resume_rva": 4158}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 81]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a5b8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b7b8ffff`

## Record 2287

R3 — neom.drv. Addresses: `{"entry_rva": 4181, "guard_rva": 22428, "native_rva": 22556, "fallback_rva": 22566, "resume_rva": 4186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 82]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e923b8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e934b8ffff`

## Record 2288

R3 — neom.drv. Addresses: `{"entry_rva": 4188, "guard_rva": 22584, "native_rva": 22712, "fallback_rva": 22723, "resume_rva": 4194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 83]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98db7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99fb7ffff`

## Record 2289

R3 — neom.drv. Addresses: `{"entry_rva": 4217, "guard_rva": 22744, "native_rva": 22872, "fallback_rva": 22882, "resume_rva": 4222}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 84]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e90bb7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e91cb7ffff`

## Record 2290

R3 — neom.drv. Addresses: `{"entry_rva": 4224, "guard_rva": 22900, "native_rva": 23028, "fallback_rva": 23039, "resume_rva": 4230}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 85]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e975b6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e987b6ffff`

## Record 2291

R3 — neom.drv. Addresses: `{"entry_rva": 4253, "guard_rva": 23060, "native_rva": 23188, "fallback_rva": 23198, "resume_rva": 4258}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 86]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9f3b5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e904b6ffff`

## Record 2292

R3 — neom.drv. Addresses: `{"entry_rva": 4260, "guard_rva": 23216, "native_rva": 23344, "fallback_rva": 23355, "resume_rva": 4266}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 87]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95db5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96fb5ffff`

## Record 2293

R3 — neom.drv. Addresses: `{"entry_rva": 4289, "guard_rva": 23376, "native_rva": 23504, "fallback_rva": 23514, "resume_rva": 4294}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 88]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9dbb4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9ecb4ffff`

## Record 2294

R3 — neom.drv. Addresses: `{"entry_rva": 4296, "guard_rva": 23532, "native_rva": 23660, "fallback_rva": 23671, "resume_rva": 4302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 89]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e945b4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e957b4ffff`

## Record 2295

R3 — neom.drv. Addresses: `{"entry_rva": 4325, "guard_rva": 23692, "native_rva": 23820, "fallback_rva": 23830, "resume_rva": 4330}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 90]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9c3b3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9d4b3ffff`

## Record 2296

R3 — neom.drv. Addresses: `{"entry_rva": 4332, "guard_rva": 23848, "native_rva": 23976, "fallback_rva": 23987, "resume_rva": 4338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 91]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92db3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fb3ffff`

## Record 2297

R3 — neom.drv. Addresses: `{"entry_rva": 4361, "guard_rva": 24008, "native_rva": 24136, "fallback_rva": 24146, "resume_rva": 4366}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 92]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9abb2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9bcb2ffff`

## Record 2298

R3 — neom.drv. Addresses: `{"entry_rva": 4368, "guard_rva": 24164, "native_rva": 24292, "fallback_rva": 24303, "resume_rva": 4374}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 93]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915b2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927b2ffff`

## Record 2299

R3 — neom.drv. Addresses: `{"entry_rva": 4397, "guard_rva": 24324, "native_rva": 24452, "fallback_rva": 24462, "resume_rva": 4402}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 94]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e993b1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9a4b1ffff`

## Record 2300

R3 — neom.drv. Addresses: `{"entry_rva": 4404, "guard_rva": 24480, "native_rva": 24608, "fallback_rva": 24619, "resume_rva": 4410}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 95]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fdb0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fb1ffff`

## Record 2301

R3 — neom.drv. Addresses: `{"entry_rva": 4433, "guard_rva": 24640, "native_rva": 24768, "fallback_rva": 24778, "resume_rva": 4438}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 96]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e97bb0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e98cb0ffff`

## Record 2302

R3 — neom.drv. Addresses: `{"entry_rva": 4440, "guard_rva": 24796, "native_rva": 24924, "fallback_rva": 24935, "resume_rva": 4446}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 97]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5afffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7afffff`

## Record 2303

R3 — neom.drv. Addresses: `{"entry_rva": 4469, "guard_rva": 24956, "native_rva": 25084, "fallback_rva": 25094, "resume_rva": 4474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 98]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e963afffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e974afffff`

## Record 2304

R3 — neom.drv. Addresses: `{"entry_rva": 4476, "guard_rva": 25112, "native_rva": 25240, "fallback_rva": 25251, "resume_rva": 4482}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 99]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cdaeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfaeffff`

## Record 2305

R3 — neom.drv. Addresses: `{"entry_rva": 4505, "guard_rva": 25272, "native_rva": 25400, "fallback_rva": 25410, "resume_rva": 4510}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 100]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e94baeffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e95caeffff`

## Record 2306

R3 — neom.drv. Addresses: `{"entry_rva": 4512, "guard_rva": 25428, "native_rva": 25556, "fallback_rva": 25567, "resume_rva": 4518}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 101]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5adffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7adffff`

## Record 2307

R3 — neom.drv. Addresses: `{"entry_rva": 4541, "guard_rva": 25588, "native_rva": 25716, "fallback_rva": 25726, "resume_rva": 4546}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 102]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e933adffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e944adffff`

## Record 2308

R3 — neom.drv. Addresses: `{"entry_rva": 4548, "guard_rva": 25744, "native_rva": 25872, "fallback_rva": 25883, "resume_rva": 4554}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 103]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99dacffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9afacffff`

## Record 2309

R3 — neom.drv. Addresses: `{"entry_rva": 4577, "guard_rva": 25904, "native_rva": 26032, "fallback_rva": 26042, "resume_rva": 4582}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 104]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e91bacffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e92cacffff`

## Record 2310

R3 — neom.drv. Addresses: `{"entry_rva": 4584, "guard_rva": 26060, "native_rva": 26188, "fallback_rva": 26199, "resume_rva": 4590}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 105]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e985abffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e997abffff`

## Record 2311

R3 — neom.drv. Addresses: `{"entry_rva": 4613, "guard_rva": 26220, "native_rva": 26348, "fallback_rva": 26358, "resume_rva": 4618}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 106]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e903abffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e914abffff`

## Record 2312

R3 — neom.drv. Addresses: `{"entry_rva": 4620, "guard_rva": 26376, "native_rva": 26504, "fallback_rva": 26515, "resume_rva": 4626}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 107]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96daaffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97faaffff`

## Record 2313

R3 — neom.drv. Addresses: `{"entry_rva": 4649, "guard_rva": 26536, "native_rva": 26664, "fallback_rva": 26674, "resume_rva": 4654}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 108]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9eba9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9fca9ffff`

## Record 2314

R3 — neom.drv. Addresses: `{"entry_rva": 4656, "guard_rva": 26692, "native_rva": 26820, "fallback_rva": 26831, "resume_rva": 4662}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 109]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e955a9ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e967a9ffff`

## Record 2315

R3 — neom.drv. Addresses: `{"entry_rva": 4685, "guard_rva": 26852, "native_rva": 26980, "fallback_rva": 26990, "resume_rva": 4690}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 110]`.

original_span: `0fc8c1ea03`
fallback_hex: `9c86e0c1c01086e09dc1ea03e9d3a8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea03e9e4a8ffff`

## Record 2316

R3 — neom.drv. Addresses: `{"entry_rva": 4692, "guard_rva": 27008, "native_rva": 27136, "fallback_rva": 27147, "resume_rva": 4698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 111]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93da8ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94fa8ffff`

## Record 2317

R3 — neom.drv. Addresses: `{"entry_rva": 4729, "guard_rva": 27168, "native_rva": 27296, "fallback_rva": 27306, "resume_rva": 4734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 112]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9c3a7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9d4a7ffff`

## Record 2318

R3 — neom.drv. Addresses: `{"entry_rva": 4736, "guard_rva": 27324, "native_rva": 27452, "fallback_rva": 27463, "resume_rva": 4742}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 113]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92da7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93fa7ffff`

## Record 2319

R3 — neom.drv. Addresses: `{"entry_rva": 4765, "guard_rva": 27484, "native_rva": 27612, "fallback_rva": 27622, "resume_rva": 4770}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 114]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9aba6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9bca6ffff`

## Record 2320

R3 — neom.drv. Addresses: `{"entry_rva": 4772, "guard_rva": 27640, "native_rva": 27768, "fallback_rva": 27779, "resume_rva": 4778}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 115]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e915a6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e927a6ffff`

## Record 2321

R3 — neom.drv. Addresses: `{"entry_rva": 4801, "guard_rva": 27800, "native_rva": 27928, "fallback_rva": 27938, "resume_rva": 4806}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 116]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e993a5ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9a4a5ffff`

## Record 2322

R3 — neom.drv. Addresses: `{"entry_rva": 4808, "guard_rva": 27956, "native_rva": 28084, "fallback_rva": 28095, "resume_rva": 4814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 117]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9fda4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90fa5ffff`

## Record 2323

R3 — neom.drv. Addresses: `{"entry_rva": 4837, "guard_rva": 28116, "native_rva": 28244, "fallback_rva": 28254, "resume_rva": 4842}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 118]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e97ba4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e98ca4ffff`

## Record 2324

R3 — neom.drv. Addresses: `{"entry_rva": 4844, "guard_rva": 28272, "native_rva": 28400, "fallback_rva": 28411, "resume_rva": 4850}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 119]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9e5a3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9f7a3ffff`

## Record 2325

R3 — neom.drv. Addresses: `{"entry_rva": 4873, "guard_rva": 28432, "native_rva": 28560, "fallback_rva": 28570, "resume_rva": 4878}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 120]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e963a3ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e974a3ffff`

## Record 2326

R3 — neom.drv. Addresses: `{"entry_rva": 4880, "guard_rva": 28588, "native_rva": 28716, "fallback_rva": 28727, "resume_rva": 4886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 121]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9cda2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9dfa2ffff`

## Record 2327

R3 — neom.drv. Addresses: `{"entry_rva": 4909, "guard_rva": 28748, "native_rva": 28876, "fallback_rva": 28886, "resume_rva": 4914}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 122]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e94ba2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e95ca2ffff`

## Record 2328

R3 — neom.drv. Addresses: `{"entry_rva": 4916, "guard_rva": 28904, "native_rva": 29032, "fallback_rva": 29043, "resume_rva": 4922}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 123]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b5a1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c7a1ffff`

## Record 2329

R3 — neom.drv. Addresses: `{"entry_rva": 4945, "guard_rva": 29064, "native_rva": 29192, "fallback_rva": 29202, "resume_rva": 4950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 124]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e933a1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e944a1ffff`

## Record 2330

R3 — neom.drv. Addresses: `{"entry_rva": 4952, "guard_rva": 29220, "native_rva": 29348, "fallback_rva": 29359, "resume_rva": 4958}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 125]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99da0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9afa0ffff`

## Record 2331

R3 — neom.drv. Addresses: `{"entry_rva": 4981, "guard_rva": 29380, "native_rva": 29508, "fallback_rva": 29518, "resume_rva": 4986}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 126]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e91ba0ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e92ca0ffff`

## Record 2332

R3 — neom.drv. Addresses: `{"entry_rva": 4988, "guard_rva": 29536, "native_rva": 29664, "fallback_rva": 29675, "resume_rva": 4994}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 127]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9859fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9979fffff`

## Record 2333

R3 — neom.drv. Addresses: `{"entry_rva": 5017, "guard_rva": 29696, "native_rva": 29824, "fallback_rva": 29834, "resume_rva": 5022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 128]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9039fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9149fffff`

## Record 2334

R3 — neom.drv. Addresses: `{"entry_rva": 5024, "guard_rva": 29852, "native_rva": 29980, "fallback_rva": 29991, "resume_rva": 5030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 129]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96d9effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97f9effff`

## Record 2335

R3 — neom.drv. Addresses: `{"entry_rva": 5053, "guard_rva": 30012, "native_rva": 30140, "fallback_rva": 30150, "resume_rva": 5058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 130]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9eb9dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9fc9dffff`

## Record 2336

R3 — neom.drv. Addresses: `{"entry_rva": 5060, "guard_rva": 30168, "native_rva": 30296, "fallback_rva": 30307, "resume_rva": 5066}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 131]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9559dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9679dffff`

## Record 2337

R3 — neom.drv. Addresses: `{"entry_rva": 5089, "guard_rva": 30328, "native_rva": 30456, "fallback_rva": 30466, "resume_rva": 5094}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 132]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9d39cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9e49cffff`

## Record 2338

R3 — neom.drv. Addresses: `{"entry_rva": 5096, "guard_rva": 30484, "native_rva": 30612, "fallback_rva": 30623, "resume_rva": 5102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 133]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d9cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f9cffff`

## Record 2339

R3 — neom.drv. Addresses: `{"entry_rva": 5125, "guard_rva": 30644, "native_rva": 30772, "fallback_rva": 30782, "resume_rva": 5130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 134]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9bb9bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9cc9bffff`

## Record 2340

R3 — neom.drv. Addresses: `{"entry_rva": 5132, "guard_rva": 30800, "native_rva": 30928, "fallback_rva": 30939, "resume_rva": 5138}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 135]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9259bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9379bffff`

## Record 2341

R3 — neom.drv. Addresses: `{"entry_rva": 5161, "guard_rva": 30960, "native_rva": 31088, "fallback_rva": 31098, "resume_rva": 5166}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 136]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e9a39affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e9b49affff`

## Record 2342

R3 — neom.drv. Addresses: `{"entry_rva": 5168, "guard_rva": 31116, "native_rva": 31244, "fallback_rva": 31255, "resume_rva": 5174}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 137]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d9affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f9affff`

## Record 2343

R3 — neom.drv. Addresses: `{"entry_rva": 5197, "guard_rva": 31276, "native_rva": 31404, "fallback_rva": 31414, "resume_rva": 5202}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 138]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e98b99ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e99c99ffff`

## Record 2344

R3 — neom.drv. Addresses: `{"entry_rva": 5204, "guard_rva": 31432, "native_rva": 31560, "fallback_rva": 31571, "resume_rva": 5210}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 139]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f598ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90799ffff`

## Record 2345

R3 — neom.drv. Addresses: `{"entry_rva": 5233, "guard_rva": 31592, "native_rva": 31720, "fallback_rva": 31730, "resume_rva": 5238}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 140]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e97398ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e98498ffff`

## Record 2346

R3 — neom.drv. Addresses: `{"entry_rva": 5240, "guard_rva": 31748, "native_rva": 31876, "fallback_rva": 31887, "resume_rva": 5246}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 141]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd97ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef97ffff`

## Record 2347

R3 — neom.drv. Addresses: `{"entry_rva": 5269, "guard_rva": 31908, "native_rva": 32036, "fallback_rva": 32046, "resume_rva": 5274}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 142]`.

original_span: `0fc8c1ea04`
fallback_hex: `9c86e0c1c01086e09dc1ea04e95b97ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea04e96c97ffff`

## Record 2348

R3 — neom.drv. Addresses: `{"entry_rva": 5276, "guard_rva": 32064, "native_rva": 32192, "fallback_rva": 32203, "resume_rva": 5282}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 143]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c596ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d796ffff`

## Record 2349

R3 — neom.drv. Addresses: `{"entry_rva": 5313, "guard_rva": 32224, "native_rva": 32352, "fallback_rva": 32362, "resume_rva": 5318}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 144]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e94b96ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e95c96ffff`

## Record 2350

R3 — neom.drv. Addresses: `{"entry_rva": 5320, "guard_rva": 32380, "native_rva": 32508, "fallback_rva": 32519, "resume_rva": 5326}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 145]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9b595ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9c795ffff`

## Record 2351

R3 — neom.drv. Addresses: `{"entry_rva": 5349, "guard_rva": 32540, "native_rva": 32668, "fallback_rva": 32678, "resume_rva": 5354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 146]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e93395ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e94495ffff`

## Record 2352

R3 — neom.drv. Addresses: `{"entry_rva": 5356, "guard_rva": 32696, "native_rva": 32824, "fallback_rva": 32835, "resume_rva": 5362}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 147]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99d94ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9af94ffff`

## Record 2353

R3 — neom.drv. Addresses: `{"entry_rva": 5385, "guard_rva": 32856, "native_rva": 32984, "fallback_rva": 32994, "resume_rva": 5390}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 148]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e91b94ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e92c94ffff`

## Record 2354

R3 — neom.drv. Addresses: `{"entry_rva": 5392, "guard_rva": 33012, "native_rva": 33140, "fallback_rva": 33151, "resume_rva": 5398}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 149]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98593ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99793ffff`

## Record 2355

R3 — neom.drv. Addresses: `{"entry_rva": 5421, "guard_rva": 33172, "native_rva": 33300, "fallback_rva": 33310, "resume_rva": 5426}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 150]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e90393ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e91493ffff`

## Record 2356

R3 — neom.drv. Addresses: `{"entry_rva": 5428, "guard_rva": 33328, "native_rva": 33456, "fallback_rva": 33467, "resume_rva": 5434}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 151]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96d92ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97f92ffff`

## Record 2357

R3 — neom.drv. Addresses: `{"entry_rva": 5457, "guard_rva": 33488, "native_rva": 33616, "fallback_rva": 33626, "resume_rva": 5462}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 152]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9eb91ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9fc91ffff`

## Record 2358

R3 — neom.drv. Addresses: `{"entry_rva": 5464, "guard_rva": 33644, "native_rva": 33772, "fallback_rva": 33783, "resume_rva": 5470}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 153]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95591ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96791ffff`

## Record 2359

R3 — neom.drv. Addresses: `{"entry_rva": 5493, "guard_rva": 33804, "native_rva": 33932, "fallback_rva": 33942, "resume_rva": 5498}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 154]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9d390ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9e490ffff`

## Record 2360

R3 — neom.drv. Addresses: `{"entry_rva": 5500, "guard_rva": 33960, "native_rva": 34088, "fallback_rva": 34099, "resume_rva": 5506}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 155]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d90ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f90ffff`

## Record 2361

R3 — neom.drv. Addresses: `{"entry_rva": 5529, "guard_rva": 34120, "native_rva": 34248, "fallback_rva": 34258, "resume_rva": 5534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 156]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9bb8fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9cc8fffff`

## Record 2362

R3 — neom.drv. Addresses: `{"entry_rva": 5536, "guard_rva": 34276, "native_rva": 34404, "fallback_rva": 34415, "resume_rva": 5542}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 157]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9258fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9378fffff`

## Record 2363

R3 — neom.drv. Addresses: `{"entry_rva": 5565, "guard_rva": 34436, "native_rva": 34564, "fallback_rva": 34574, "resume_rva": 5570}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 158]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9a38effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9b48effff`

## Record 2364

R3 — neom.drv. Addresses: `{"entry_rva": 5572, "guard_rva": 34592, "native_rva": 34720, "fallback_rva": 34731, "resume_rva": 5578}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 159]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d8effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f8effff`

## Record 2365

R3 — neom.drv. Addresses: `{"entry_rva": 5601, "guard_rva": 34752, "native_rva": 34880, "fallback_rva": 34890, "resume_rva": 5606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 160]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e98b8dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e99c8dffff`

## Record 2366

R3 — neom.drv. Addresses: `{"entry_rva": 5608, "guard_rva": 34908, "native_rva": 35036, "fallback_rva": 35047, "resume_rva": 5614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 161]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f58cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9078dffff`

## Record 2367

R3 — neom.drv. Addresses: `{"entry_rva": 5637, "guard_rva": 35068, "native_rva": 35196, "fallback_rva": 35206, "resume_rva": 5642}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 162]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9738cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9848cffff`

## Record 2368

R3 — neom.drv. Addresses: `{"entry_rva": 5644, "guard_rva": 35224, "native_rva": 35352, "fallback_rva": 35363, "resume_rva": 5650}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 163]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd8bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef8bffff`

## Record 2369

R3 — neom.drv. Addresses: `{"entry_rva": 5673, "guard_rva": 35384, "native_rva": 35512, "fallback_rva": 35522, "resume_rva": 5678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 164]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e95b8bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e96c8bffff`

## Record 2370

R3 — neom.drv. Addresses: `{"entry_rva": 5680, "guard_rva": 35540, "native_rva": 35668, "fallback_rva": 35679, "resume_rva": 5686}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 165]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c58affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d78affff`

## Record 2371

R3 — neom.drv. Addresses: `{"entry_rva": 5709, "guard_rva": 35700, "native_rva": 35828, "fallback_rva": 35838, "resume_rva": 5714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 166]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9438affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9548affff`

## Record 2372

R3 — neom.drv. Addresses: `{"entry_rva": 5716, "guard_rva": 35856, "native_rva": 35984, "fallback_rva": 35995, "resume_rva": 5722}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 167]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad89ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf89ffff`

## Record 2373

R3 — neom.drv. Addresses: `{"entry_rva": 5745, "guard_rva": 36016, "native_rva": 36144, "fallback_rva": 36154, "resume_rva": 5750}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 168]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e92b89ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e93c89ffff`

## Record 2374

R3 — neom.drv. Addresses: `{"entry_rva": 5752, "guard_rva": 36172, "native_rva": 36300, "fallback_rva": 36311, "resume_rva": 5758}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 169]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99588ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a788ffff`

## Record 2375

R3 — neom.drv. Addresses: `{"entry_rva": 5781, "guard_rva": 36332, "native_rva": 36460, "fallback_rva": 36470, "resume_rva": 5786}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 170]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e91388ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e92488ffff`

## Record 2376

R3 — neom.drv. Addresses: `{"entry_rva": 5788, "guard_rva": 36488, "native_rva": 36616, "fallback_rva": 36627, "resume_rva": 5794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 171]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d87ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f87ffff`

## Record 2377

R3 — neom.drv. Addresses: `{"entry_rva": 5817, "guard_rva": 36648, "native_rva": 36776, "fallback_rva": 36786, "resume_rva": 5822}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 172]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9fb86ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e90c87ffff`

## Record 2378

R3 — neom.drv. Addresses: `{"entry_rva": 5824, "guard_rva": 36804, "native_rva": 36932, "fallback_rva": 36943, "resume_rva": 5830}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 173]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e96586ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e97786ffff`

## Record 2379

R3 — neom.drv. Addresses: `{"entry_rva": 5853, "guard_rva": 36964, "native_rva": 37092, "fallback_rva": 37102, "resume_rva": 5858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 174]`.

original_span: `0fc8c1ea05`
fallback_hex: `9c86e0c1c01086e09dc1ea05e9e385ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea05e9f485ffff`

## Record 2380

R3 — neom.drv. Addresses: `{"entry_rva": 5860, "guard_rva": 37120, "native_rva": 37248, "fallback_rva": 37259, "resume_rva": 5866}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 175]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d85ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f85ffff`

## Record 2381

R3 — neom.drv. Addresses: `{"entry_rva": 5897, "guard_rva": 37280, "native_rva": 37408, "fallback_rva": 37418, "resume_rva": 5902}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 176]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9d384ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9e484ffff`

## Record 2382

R3 — neom.drv. Addresses: `{"entry_rva": 5904, "guard_rva": 37436, "native_rva": 37564, "fallback_rva": 37575, "resume_rva": 5910}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 177]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93d84ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94f84ffff`

## Record 2383

R3 — neom.drv. Addresses: `{"entry_rva": 5933, "guard_rva": 37596, "native_rva": 37724, "fallback_rva": 37734, "resume_rva": 5938}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 178]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9bb83ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9cc83ffff`

## Record 2384

R3 — neom.drv. Addresses: `{"entry_rva": 5940, "guard_rva": 37752, "native_rva": 37880, "fallback_rva": 37891, "resume_rva": 5946}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 179]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e92583ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e93783ffff`

## Record 2385

R3 — neom.drv. Addresses: `{"entry_rva": 5969, "guard_rva": 37912, "native_rva": 38040, "fallback_rva": 38050, "resume_rva": 5974}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 180]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9a382ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9b482ffff`

## Record 2386

R3 — neom.drv. Addresses: `{"entry_rva": 5976, "guard_rva": 38068, "native_rva": 38196, "fallback_rva": 38207, "resume_rva": 5982}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 181]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90d82ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91f82ffff`

## Record 2387

R3 — neom.drv. Addresses: `{"entry_rva": 6005, "guard_rva": 38228, "native_rva": 38356, "fallback_rva": 38366, "resume_rva": 6010}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 182]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e98b81ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e99c81ffff`

## Record 2388

R3 — neom.drv. Addresses: `{"entry_rva": 6012, "guard_rva": 38384, "native_rva": 38512, "fallback_rva": 38523, "resume_rva": 6018}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 183]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9f580ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e90781ffff`

## Record 2389

R3 — neom.drv. Addresses: `{"entry_rva": 6041, "guard_rva": 38544, "native_rva": 38672, "fallback_rva": 38682, "resume_rva": 6046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 184]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e97380ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e98480ffff`

## Record 2390

R3 — neom.drv. Addresses: `{"entry_rva": 6048, "guard_rva": 38700, "native_rva": 38828, "fallback_rva": 38839, "resume_rva": 6054}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 185]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9dd7fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ef7fffff`

## Record 2391

R3 — neom.drv. Addresses: `{"entry_rva": 6077, "guard_rva": 38860, "native_rva": 38988, "fallback_rva": 38998, "resume_rva": 6082}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 186]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e95b7fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e96c7fffff`

## Record 2392

R3 — neom.drv. Addresses: `{"entry_rva": 6084, "guard_rva": 39016, "native_rva": 39144, "fallback_rva": 39155, "resume_rva": 6090}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 187]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c57effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d77effff`

## Record 2393

R3 — neom.drv. Addresses: `{"entry_rva": 6113, "guard_rva": 39176, "native_rva": 39304, "fallback_rva": 39314, "resume_rva": 6118}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 188]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9437effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9547effff`

## Record 2394

R3 — neom.drv. Addresses: `{"entry_rva": 6120, "guard_rva": 39332, "native_rva": 39460, "fallback_rva": 39471, "resume_rva": 6126}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 189]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad7dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf7dffff`

## Record 2395

R3 — neom.drv. Addresses: `{"entry_rva": 6149, "guard_rva": 39492, "native_rva": 39620, "fallback_rva": 39630, "resume_rva": 6154}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 190]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e92b7dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e93c7dffff`

## Record 2396

R3 — neom.drv. Addresses: `{"entry_rva": 6156, "guard_rva": 39648, "native_rva": 39776, "fallback_rva": 39787, "resume_rva": 6162}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 191]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9957cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a77cffff`

## Record 2397

R3 — neom.drv. Addresses: `{"entry_rva": 6185, "guard_rva": 39808, "native_rva": 39936, "fallback_rva": 39946, "resume_rva": 6190}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 192]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9137cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9247cffff`

## Record 2398

R3 — neom.drv. Addresses: `{"entry_rva": 6192, "guard_rva": 39964, "native_rva": 40092, "fallback_rva": 40103, "resume_rva": 6198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 193]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d7bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f7bffff`

## Record 2399

R3 — neom.drv. Addresses: `{"entry_rva": 6221, "guard_rva": 40124, "native_rva": 40252, "fallback_rva": 40262, "resume_rva": 6226}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 194]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9fb7affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e90c7bffff`

## Record 2400

R3 — neom.drv. Addresses: `{"entry_rva": 6228, "guard_rva": 40280, "native_rva": 40408, "fallback_rva": 40419, "resume_rva": 6234}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 195]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9657affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9777affff`

## Record 2401

R3 — neom.drv. Addresses: `{"entry_rva": 6257, "guard_rva": 40440, "native_rva": 40568, "fallback_rva": 40578, "resume_rva": 6262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 196]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9e379ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9f479ffff`

## Record 2402

R3 — neom.drv. Addresses: `{"entry_rva": 6264, "guard_rva": 40596, "native_rva": 40724, "fallback_rva": 40735, "resume_rva": 6270}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 197]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d79ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f79ffff`

## Record 2403

R3 — neom.drv. Addresses: `{"entry_rva": 6293, "guard_rva": 40756, "native_rva": 40884, "fallback_rva": 40894, "resume_rva": 6298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 198]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9cb78ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9dc78ffff`

## Record 2404

R3 — neom.drv. Addresses: `{"entry_rva": 6300, "guard_rva": 40912, "native_rva": 41040, "fallback_rva": 41051, "resume_rva": 6306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 199]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e93578ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e94778ffff`

## Record 2405

R3 — neom.drv. Addresses: `{"entry_rva": 6329, "guard_rva": 41072, "native_rva": 41200, "fallback_rva": 41210, "resume_rva": 6334}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 200]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e9b377ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9c477ffff`

## Record 2406

R3 — neom.drv. Addresses: `{"entry_rva": 6336, "guard_rva": 41228, "native_rva": 41356, "fallback_rva": 41367, "resume_rva": 6342}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 201]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91d77ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92f77ffff`

## Record 2407

R3 — neom.drv. Addresses: `{"entry_rva": 6365, "guard_rva": 41388, "native_rva": 41516, "fallback_rva": 41526, "resume_rva": 6370}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 202]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e99b76ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e9ac76ffff`

## Record 2408

R3 — neom.drv. Addresses: `{"entry_rva": 6372, "guard_rva": 41544, "native_rva": 41672, "fallback_rva": 41683, "resume_rva": 6378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 203]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e90576ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e91776ffff`

## Record 2409

R3 — neom.drv. Addresses: `{"entry_rva": 6401, "guard_rva": 41704, "native_rva": 41832, "fallback_rva": 41842, "resume_rva": 6406}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 204]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e98375ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e99475ffff`

## Record 2410

R3 — neom.drv. Addresses: `{"entry_rva": 6408, "guard_rva": 41860, "native_rva": 41988, "fallback_rva": 41999, "resume_rva": 6414}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 205]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ed74ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ff74ffff`

## Record 2411

R3 — neom.drv. Addresses: `{"entry_rva": 6437, "guard_rva": 42020, "native_rva": 42148, "fallback_rva": 42158, "resume_rva": 6442}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 206]`.

original_span: `0fc8c1ea06`
fallback_hex: `9c86e0c1c01086e09dc1ea06e96b74ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea06e97c74ffff`

## Record 2412

R3 — neom.drv. Addresses: `{"entry_rva": 6444, "guard_rva": 42176, "native_rva": 42304, "fallback_rva": 42315, "resume_rva": 6450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 207]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d573ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e773ffff`

## Record 2413

R3 — neom.drv. Addresses: `{"entry_rva": 6481, "guard_rva": 42336, "native_rva": 42464, "fallback_rva": 42474, "resume_rva": 6486}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 208]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e95b73ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e96c73ffff`

## Record 2414

R3 — neom.drv. Addresses: `{"entry_rva": 6488, "guard_rva": 42492, "native_rva": 42620, "fallback_rva": 42631, "resume_rva": 6494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 209]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9c572ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9d772ffff`

## Record 2415

R3 — neom.drv. Addresses: `{"entry_rva": 6517, "guard_rva": 42652, "native_rva": 42780, "fallback_rva": 42790, "resume_rva": 6522}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 210]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e94372ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e95472ffff`

## Record 2416

R3 — neom.drv. Addresses: `{"entry_rva": 6524, "guard_rva": 42808, "native_rva": 42936, "fallback_rva": 42947, "resume_rva": 6530}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 211]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ad71ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9bf71ffff`

## Record 2417

R3 — neom.drv. Addresses: `{"entry_rva": 6553, "guard_rva": 42968, "native_rva": 43096, "fallback_rva": 43106, "resume_rva": 6558}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 212]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e92b71ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e93c71ffff`

## Record 2418

R3 — neom.drv. Addresses: `{"entry_rva": 6560, "guard_rva": 43124, "native_rva": 43252, "fallback_rva": 43263, "resume_rva": 6566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 213]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e99570ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9a770ffff`

## Record 2419

R3 — neom.drv. Addresses: `{"entry_rva": 6589, "guard_rva": 43284, "native_rva": 43412, "fallback_rva": 43422, "resume_rva": 6594}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 214]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e91370ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e92470ffff`

## Record 2420

R3 — neom.drv. Addresses: `{"entry_rva": 6596, "guard_rva": 43440, "native_rva": 43568, "fallback_rva": 43579, "resume_rva": 6602}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 215]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97d6fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98f6fffff`

## Record 2421

R3 — neom.drv. Addresses: `{"entry_rva": 6625, "guard_rva": 43600, "native_rva": 43728, "fallback_rva": 43738, "resume_rva": 6630}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 216]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9fb6effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e90c6fffff`

## Record 2422

R3 — neom.drv. Addresses: `{"entry_rva": 6632, "guard_rva": 43756, "native_rva": 43884, "fallback_rva": 43895, "resume_rva": 6638}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 217]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9656effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9776effff`

## Record 2423

R3 — neom.drv. Addresses: `{"entry_rva": 6661, "guard_rva": 43916, "native_rva": 44044, "fallback_rva": 44054, "resume_rva": 6666}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 218]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9e36dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9f46dffff`

## Record 2424

R3 — neom.drv. Addresses: `{"entry_rva": 6668, "guard_rva": 44072, "native_rva": 44200, "fallback_rva": 44211, "resume_rva": 6674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 219]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e94d6dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e95f6dffff`

## Record 2425

R3 — neom.drv. Addresses: `{"entry_rva": 6697, "guard_rva": 44232, "native_rva": 44360, "fallback_rva": 44370, "resume_rva": 6702}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 220]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9cb6cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9dc6cffff`

## Record 2426

R3 — neom.drv. Addresses: `{"entry_rva": 6704, "guard_rva": 44388, "native_rva": 44516, "fallback_rva": 44527, "resume_rva": 6710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 221]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9356cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9476cffff`

## Record 2427

R3 — neom.drv. Addresses: `{"entry_rva": 6733, "guard_rva": 44548, "native_rva": 44676, "fallback_rva": 44686, "resume_rva": 6738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 222]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9b36bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9c46bffff`

## Record 2428

R3 — neom.drv. Addresses: `{"entry_rva": 6740, "guard_rva": 44704, "native_rva": 44832, "fallback_rva": 44843, "resume_rva": 6746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 223]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e91d6bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e92f6bffff`

## Record 2429

R3 — neom.drv. Addresses: `{"entry_rva": 6769, "guard_rva": 44864, "native_rva": 44992, "fallback_rva": 45002, "resume_rva": 6774}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 224]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e99b6affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e9ac6affff`

## Record 2430

R3 — neom.drv. Addresses: `{"entry_rva": 6776, "guard_rva": 45020, "native_rva": 45148, "fallback_rva": 45159, "resume_rva": 6782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 225]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9056affff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9176affff`

## Record 2431

R3 — neom.drv. Addresses: `{"entry_rva": 6805, "guard_rva": 45180, "native_rva": 45308, "fallback_rva": 45318, "resume_rva": 6810}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 226]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e98369ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e99469ffff`

## Record 2432

R3 — neom.drv. Addresses: `{"entry_rva": 6812, "guard_rva": 45336, "native_rva": 45464, "fallback_rva": 45475, "resume_rva": 6818}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 227]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9ed68ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9ff68ffff`

## Record 2433

R3 — neom.drv. Addresses: `{"entry_rva": 6841, "guard_rva": 45496, "native_rva": 45624, "fallback_rva": 45634, "resume_rva": 6846}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 228]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e96b68ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e97c68ffff`

## Record 2434

R3 — neom.drv. Addresses: `{"entry_rva": 6848, "guard_rva": 45652, "native_rva": 45780, "fallback_rva": 45791, "resume_rva": 6854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 229]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9d567ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9e767ffff`

## Record 2435

R3 — neom.drv. Addresses: `{"entry_rva": 6877, "guard_rva": 45812, "native_rva": 45940, "fallback_rva": 45950, "resume_rva": 6882}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 230]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e95367ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e96467ffff`

## Record 2436

R3 — neom.drv. Addresses: `{"entry_rva": 6884, "guard_rva": 45968, "native_rva": 46096, "fallback_rva": 46107, "resume_rva": 6890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 231]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9bd66ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9cf66ffff`

## Record 2437

R3 — neom.drv. Addresses: `{"entry_rva": 6913, "guard_rva": 46128, "native_rva": 46256, "fallback_rva": 46266, "resume_rva": 6918}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 232]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e93b66ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e94c66ffff`

## Record 2438

R3 — neom.drv. Addresses: `{"entry_rva": 6920, "guard_rva": 46284, "native_rva": 46412, "fallback_rva": 46423, "resume_rva": 6926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 233]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e9a565ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e9b765ffff`

## Record 2439

R3 — neom.drv. Addresses: `{"entry_rva": 6949, "guard_rva": 46444, "native_rva": 46572, "fallback_rva": 46582, "resume_rva": 6954}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 234]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e92365ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e93465ffff`

## Record 2440

R3 — neom.drv. Addresses: `{"entry_rva": 6956, "guard_rva": 46600, "native_rva": 46728, "fallback_rva": 46739, "resume_rva": 6962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 235]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e98d64ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e99f64ffff`

## Record 2441

R3 — neom.drv. Addresses: `{"entry_rva": 6985, "guard_rva": 46760, "native_rva": 46888, "fallback_rva": 46898, "resume_rva": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 236]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e90b64ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e91c64ffff`

## Record 2442

R3 — neom.drv. Addresses: `{"entry_rva": 6992, "guard_rva": 46916, "native_rva": 47044, "fallback_rva": 47055, "resume_rva": 6998}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 237]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e97563ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e98763ffff`

## Record 2443

R3 — neom.drv. Addresses: `{"entry_rva": 7021, "guard_rva": 47076, "native_rva": 47204, "fallback_rva": 47214, "resume_rva": 7026}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 238]`.

original_span: `0fc8c1ea07`
fallback_hex: `9c86e0c1c01086e09dc1ea07e9f362ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1ea07e90463ffff`

## Record 2444

R3 — neom.drv. Addresses: `{"entry_rva": 7028, "guard_rva": 47232, "native_rva": 47360, "fallback_rva": 47371, "resume_rva": 7034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 239]`.

original_span: `0fca0ad18903`
fallback_hex: `9c86f2c1c21086f29d0ad18903e95d62ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca0ad18903e96f62ffff`

## Record 2445

R3 — neom.drv. Addresses: `{"entry_rva": 7085, "guard_rva": 47392, "native_rva": 47520, "fallback_rva": 47532, "resume_rva": 7092}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 240]`.

original_span: `0fc8d3ea660b03`
fallback_hex: `9c86e0c1c01086e09dd3ea660b03e9f561ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc8d3ea660b03e90862ffff`

## Record 2446

R3 — neom.drv. Addresses: `{"entry_rva": 7092, "guard_rva": 47552, "native_rva": 47680, "fallback_rva": 47691, "resume_rva": 7098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[2, "segments", 0, "sites", 241]`.

original_span: `0fca660b141f`
fallback_hex: `9c86f2c1c21086f29d660b141fe95d61ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fca660b141fe96f61ffff`

## Record 2447

R3 — dibeng.dll. Addresses: `{"entry_rva": 13556, "guard_rva": 57072, "native_rva": 57200, "fallback_rva": 57212, "resume_rva": 13563}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 0]`.

original_span: `0fc88b0683ee04`
fallback_hex: `9c86e0c1c01086e09d8b0683ee04e96c55ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b0683ee04e97f55ffff`

## Record 2448

R3 — dibeng.dll. Addresses: `{"entry_rva": 13563, "guard_rva": 57232, "native_rva": 57360, "fallback_rva": 57372, "resume_rva": 13570}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 1]`.

original_span: `0fc88b1e83c604`
fallback_hex: `9c86e0c1c01086e09d8b1e83c604e9d354ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b1e83c604e9e654ffff`

## Record 2449

R3 — dibeng.dll. Addresses: `{"entry_rva": 13594, "guard_rva": 57392, "native_rva": 57520, "fallback_rva": 57532, "resume_rva": 13601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 2]`.

original_span: `0fcb8b1e83ee04`
fallback_hex: `9c86fbc1c31086fb9d8b1e83ee04e95254ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b1e83ee04e96554ffff`

## Record 2450

R3 — dibeng.dll. Addresses: `{"entry_rva": 13601, "guard_rva": 57552, "native_rva": 57680, "fallback_rva": 57690, "resume_rva": 13606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 3]`.

original_span: `0fcb668b06`
fallback_hex: `9c86fbc1c31086fb9d668b06e9bb53ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b06e9cc53ffff`

## Record 2451

R3 — dibeng.dll. Addresses: `{"entry_rva": 13635, "guard_rva": 57708, "native_rva": 57836, "fallback_rva": 57846, "resume_rva": 13640}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 4]`.

original_span: `0fc8668b06`
fallback_hex: `9c86e0c1c01086e09d668b06e94153ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b06e95253ffff`

## Record 2452

R3 — dibeng.dll. Addresses: `{"entry_rva": 13643, "guard_rva": 57864, "native_rva": 57992, "fallback_rva": 58002, "resume_rva": 13648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 5]`.

original_span: `0fc8668b1e`
fallback_hex: `9c86e0c1c01086e09d668b1ee9ad52ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b1ee9be52ffff`

## Record 2453

R3 — dibeng.dll. Addresses: `{"entry_rva": 13677, "guard_rva": 58020, "native_rva": 58148, "fallback_rva": 58158, "resume_rva": 13682}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 6]`.

original_span: `0fcb668b1e`
fallback_hex: `9c86fbc1c31086fb9d668b1ee93352ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b1ee94452ffff`

## Record 2454

R3 — dibeng.dll. Addresses: `{"entry_rva": 13685, "guard_rva": 58176, "native_rva": 58304, "fallback_rva": 58316, "resume_rva": 13692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 7]`.

original_span: `0fcb8b0683c604`
fallback_hex: `9c86fbc1c31086fb9d8b0683c604e99d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b0683c604e9b051ffff`

## Record 2455

R3 — dibeng.dll. Addresses: `{"entry_rva": 13732, "guard_rva": 58336, "native_rva": 58464, "fallback_rva": 58475, "resume_rva": 13738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 8]`.

original_span: `0fc80facd808`
fallback_hex: `9c86e0c1c01086e09d0facd808e92d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80facd808e93f51ffff`

## Record 2456

R3 — dibeng.dll. Addresses: `{"entry_rva": 13749, "guard_rva": 58496, "native_rva": 58624, "fallback_rva": 58634, "resume_rva": 13754}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[3, "segments", 0, "sites", 9]`.

original_span: `0fc8dd3306`
fallback_hex: `9c86e0c1c01086e09ddd3306e99f50ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8dd3306e9b050ffff`

## Record 2516

R3 — not identified in this record. Addresses: `{"address": "0x20e65"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[23]`.

original_instruction: `bswap edi`

## Record 2517

R3 — ctndw.vxd. Addresses: `{"address": "0x5b00"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[24]`.

original_instruction: `bswap eax`

## Record 2518

R3 — ctndw.vxd. Addresses: `{"address": "0x6aac"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[25]`.

original_instruction: `bswap eax`

## Record 2519

R3 — ctndw.vxd. Addresses: `{"address": "0x6efa"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[26]`.

original_instruction: `bswap eax`

## Record 2520

R3 — octk32.vxd. Addresses: `{"address": "0x32bb"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[27]`.

original_instruction: `bswap eax`

## Record 2521

R3 — octk32.vxd. Addresses: `{"address": "0x3b9f"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[28]`.

original_instruction: `bswap eax`

## Record 2522

R3 — octk32.vxd. Addresses: `{"address": "0x3c03"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[29]`.

original_instruction: `bswap eax`

## Record 2523

R3 — octk32.vxd. Addresses: `{"address": "0x3e05"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[30]`.

original_instruction: `bswap esp`

## Record 2524

R3 — octk32.vxd. Addresses: `{"address": "0x6365"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[31]`.

original_instruction: `bswap eax`

## Record 2525

R3 — smc8100w.vxd. Addresses: `{"address": "0xdae1"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[32]`.

original_instruction: `bswap edx`

## Record 2526

R3 — smc8100w.vxd. Addresses: `{"address": "0xdf57"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[33]`.

original_instruction: `bswap edx`

## Record 2527

R3 — t20n3.vxd. Addresses: `{"address": "0x24d0"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[34]`.

original_instruction: `bswap eax`

## Record 2528

R3 — t20n3.vxd. Addresses: `{"address": "0x24e4"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[35]`.

original_instruction: `bswap eax`

## Record 2529

R3 — t20n3.vxd. Addresses: `{"address": "0x2b06"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[36]`.

original_instruction: `bswap eax`

## Record 2530

R3 — t20n3.vxd. Addresses: `{"address": "0x2fdc"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[37]`.

original_instruction: `bswap eax`

## Record 2531

R3 — t30n3.vxd. Addresses: `{"address": "0x2430"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[38]`.

original_instruction: `bswap eax`

## Record 2532

R3 — t30n3.vxd. Addresses: `{"address": "0x2444"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[39]`.

original_instruction: `bswap eax`

## Record 2533

R3 — t30n3.vxd. Addresses: `{"address": "0x2a66"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[40]`.

original_instruction: `bswap eax`

## Record 2534

R3 — t30n3.vxd. Addresses: `{"address": "0x2f3c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[41]`.

original_instruction: `bswap eax`

## Record 2535

R3 — vpicd.vxd. Addresses: `{"address": "0x62"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[42]`.

original_instruction: `bswap ebp`

## Record 2536

R3 — vpicd.vxd. Addresses: `{"address": "0x314"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[43]`.

original_instruction: `bswap ebp`

## Record 2537

R3 — vtdapi.vxd. Addresses: `{"address": "0x1f1"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[44]`.

original_instruction: `bswap ebp`

## Record 2538

R3 — unimodem.vxd. Addresses: `{"address": "0x3df"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[45]`.

original_instruction: `bswap ebp`

## Record 2623

R3 — 1394bus.sys. Addresses: `{"entry_rva": 914, "guard_rva": 58448, "native_rva": 58576, "fallback_rva": 58586, "resume_rva": 919}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 0]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9bd1effff`

## Record 2624

R3 — 1394bus.sys. Addresses: `{"entry_rva": 996, "guard_rva": 58608, "native_rva": 58736, "fallback_rva": 58746, "resume_rva": 1001}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 1]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e96f1effff`

## Record 2625

R3 — 1394bus.sys. Addresses: `{"entry_rva": 11009, "guard_rva": 58768, "native_rva": 58896, "fallback_rva": 58906, "resume_rva": 11014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 2]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e9ec44ffff`

## Record 2626

R3 — 1394bus.sys. Addresses: `{"entry_rva": 11875, "guard_rva": 58928, "native_rva": 58928, "fallback_rva": 58928, "resume_rva": 11886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 3]`.

original_span: `8b7d9889431c8b45e08b30`
guard_hex: ``
native_hex: `8b7d9889431c8b45e08b30e92e48ffff`

## Record 2627

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12005, "guard_rva": 58944, "native_rva": 59072, "fallback_rva": 59079, "resume_rva": 12007}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 4]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e92048ffff`

## Record 2628

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12028, "guard_rva": 59104, "native_rva": 59232, "fallback_rva": 59242, "resume_rva": 12033}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 5]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e99747ffff`

## Record 2629

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12055, "guard_rva": 59264, "native_rva": 59392, "fallback_rva": 59402, "resume_rva": 12060}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 6]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e91247ffff`

## Record 2630

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12009, "guard_rva": 59424, "native_rva": 59424, "fallback_rva": 59424, "resume_rva": 12020}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 7]`.

original_span: `8b45e4668b400c663d0400`
guard_hex: ``
native_hex: `8b45e4668b400c663d0400e9c446ffff`

## Record 2631

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12115, "guard_rva": 59440, "native_rva": 59568, "fallback_rva": 59575, "resume_rva": 12117}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 8]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e99e46ffff`

## Record 2632

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12181, "guard_rva": 59600, "native_rva": 59728, "fallback_rva": 59738, "resume_rva": 12186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 9]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94046ffff`

## Record 2633

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12132, "guard_rva": 59760, "native_rva": 59760, "fallback_rva": 59760, "resume_rva": 12142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 10]`.

original_span: `8b45e4897b1c668b400c`
guard_hex: ``
native_hex: `8b45e4897b1c668b400ce9ef45ffff`

## Record 2634

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12229, "guard_rva": 59776, "native_rva": 59904, "fallback_rva": 59911, "resume_rva": 12231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 11]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9c045ffff`

## Record 2635

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12271, "guard_rva": 59936, "native_rva": 60064, "fallback_rva": 60074, "resume_rva": 12276}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94a45ffff`

## Record 2636

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12250, "guard_rva": 60096, "native_rva": 60096, "fallback_rva": 60096, "resume_rva": 12262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 13]`.

original_span: `d1e98b44011089450c8b450c`
guard_hex: ``
native_hex: `d1e98b44011089450c8b450ce91545ffff`

## Record 2637

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12299, "guard_rva": 60128, "native_rva": 60256, "fallback_rva": 60263, "resume_rva": 12301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 14]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9a644ffff`

## Record 2638

R3 — 1394bus.sys. Addresses: `{"entry_rva": 12339, "guard_rva": 60288, "native_rva": 60416, "fallback_rva": 60426, "resume_rva": 12344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 15]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92e44ffff`

## Record 2639

R3 — 1394bus.sys. Addresses: `{"entry_rva": 18170, "guard_rva": 60448, "native_rva": 60576, "fallback_rva": 60586, "resume_rva": 18175}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 16]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9555affff`

## Record 2640

R3 — 1394bus.sys. Addresses: `{"entry_rva": 18248, "guard_rva": 60608, "native_rva": 60736, "fallback_rva": 60746, "resume_rva": 18253}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 17]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9035affff`

## Record 2641

R3 — 1394bus.sys. Addresses: `{"entry_rva": 23926, "guard_rva": 60768, "native_rva": 60896, "fallback_rva": 60906, "resume_rva": 23931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 18]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9916fffff`

## Record 2642

R3 — 1394bus.sys. Addresses: `{"entry_rva": 24557, "guard_rva": 60928, "native_rva": 61056, "fallback_rva": 61066, "resume_rva": 24562}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 19]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96871ffff`

## Record 2643

R3 — 1394bus.sys. Addresses: `{"entry_rva": 31520, "guard_rva": 61088, "native_rva": 61216, "fallback_rva": 61226, "resume_rva": 31525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 20]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fb8bffff`

## Record 2644

R3 — 1394bus.sys. Addresses: `{"entry_rva": 31965, "guard_rva": 61248, "native_rva": 61376, "fallback_rva": 61386, "resume_rva": 31970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 21]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e9188dffff`

## Record 2645

R3 — 1394bus.sys. Addresses: `{"entry_rva": 33268, "guard_rva": 61408, "native_rva": 61536, "fallback_rva": 61546, "resume_rva": 33273}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 22]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f91ffff`

## Record 2646

R3 — 1394bus.sys. Addresses: `{"entry_rva": 33284, "guard_rva": 61568, "native_rva": 61696, "fallback_rva": 61706, "resume_rva": 33289}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 23]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9ff90ffff`

## Record 2647

R3 — 1394bus.sys. Addresses: `{"entry_rva": 33366, "guard_rva": 61728, "native_rva": 61856, "fallback_rva": 61866, "resume_rva": 33371}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 24]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9b190ffff`

## Record 2648

R3 — 1394bus.sys. Addresses: `{"entry_rva": 33390, "guard_rva": 61888, "native_rva": 62016, "fallback_rva": 62026, "resume_rva": 33395}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "sites", 25]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92990ffff`

## Record 2649

R3 — 1394bus.sys. Addresses: `{"rva": 914}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 0]`.

fallback_hex: `8b45f09c86e0c1c01086e09de9ac1effff`

## Record 2650

R3 — 1394bus.sys. Addresses: `{"rva": 996}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 1]`.

fallback_hex: `8b45f09c86e0c1c01086e09de95e1effff`

## Record 2651

R3 — 1394bus.sys. Addresses: `{"rva": 11009}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 2]`.

fallback_hex: `8b45ec9c86e0c1c01086e09de9db44ffff`

## Record 2652

R3 — 1394bus.sys. Addresses: `{"rva": 11875}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 3]`.

fallback_hex: `8b7d9889431c8b45e08b30e92e48ffff`

## Record 2653

R3 — 1394bus.sys. Addresses: `{"rva": 12005, "bridge_rva": 11880}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 4]`.

fallback_hex: `9c86e0c1c01086e09de91248ffff`

## Record 2654

R3 — 1394bus.sys. Addresses: `{"rva": 12028}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 5]`.

fallback_hex: `8b45a09c86e0c1c01086e09de98647ffff`

## Record 2655

R3 — 1394bus.sys. Addresses: `{"rva": 12055}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 6]`.

fallback_hex: `8b45a09c86e0c1c01086e09de90147ffff`

## Record 2656

R3 — 1394bus.sys. Addresses: `{"rva": 12009}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 7]`.

fallback_hex: `8b45e4668b400c663d0400e9c446ffff`

## Record 2657

R3 — 1394bus.sys. Addresses: `{"rva": 12115, "bridge_rva": 12014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 8]`.

fallback_hex: `9c86e0c1c01086e09de99046ffff`

## Record 2658

R3 — 1394bus.sys. Addresses: `{"rva": 12181}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 9]`.

fallback_hex: `8b450c9c86e0c1c01086e09de92f46ffff`

## Record 2659

R3 — 1394bus.sys. Addresses: `{"rva": 12132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 10]`.

fallback_hex: `8b45e4897b1c668b400ce9ef45ffff`

## Record 2660

R3 — 1394bus.sys. Addresses: `{"rva": 12229, "bridge_rva": 12137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 11]`.

fallback_hex: `9c86e0c1c01086e09de9b245ffff`

## Record 2661

R3 — 1394bus.sys. Addresses: `{"rva": 12271}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 12]`.

fallback_hex: `8b450c9c86e0c1c01086e09de93945ffff`

## Record 2662

R3 — 1394bus.sys. Addresses: `{"rva": 12250}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 13]`.

fallback_hex: `d1e98b44011089450c8b450ce91545ffff`

## Record 2663

R3 — 1394bus.sys. Addresses: `{"rva": 12299, "bridge_rva": 12255}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 14]`.

fallback_hex: `9c86e0c1c01086e09de99844ffff`

## Record 2664

R3 — 1394bus.sys. Addresses: `{"rva": 12339}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 15]`.

fallback_hex: `8b450c9c86e0c1c01086e09de91d44ffff`

## Record 2665

R3 — 1394bus.sys. Addresses: `{"rva": 18170}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 16]`.

fallback_hex: `8b45109c86e0c1c01086e09de9445affff`

## Record 2666

R3 — 1394bus.sys. Addresses: `{"rva": 18248}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 17]`.

fallback_hex: `8b45109c86e0c1c01086e09de9f259ffff`

## Record 2667

R3 — 1394bus.sys. Addresses: `{"rva": 23926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 18]`.

fallback_hex: `8b45089c86e0c1c01086e09de9806fffff`

## Record 2668

R3 — 1394bus.sys. Addresses: `{"rva": 24557}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 19]`.

fallback_hex: `8b45089c86e0c1c01086e09de95771ffff`

## Record 2669

R3 — 1394bus.sys. Addresses: `{"rva": 31520}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 20]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9ea8bffff`

## Record 2670

R3 — 1394bus.sys. Addresses: `{"rva": 31965}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 21]`.

fallback_hex: `8b45f49c86e0c1c01086e09de9078dffff`

## Record 2671

R3 — 1394bus.sys. Addresses: `{"rva": 33268}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 22]`.

fallback_hex: `8b45089c86e0c1c01086e09de97e91ffff`

## Record 2672

R3 — 1394bus.sys. Addresses: `{"rva": 33284}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 23]`.

fallback_hex: `8b45089c86e0c1c01086e09de9ee90ffff`

## Record 2673

R3 — 1394bus.sys. Addresses: `{"rva": 33366}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 24]`.

fallback_hex: `8b45089c86e0c1c01086e09de9a090ffff`

## Record 2674

R3 — 1394bus.sys. Addresses: `{"rva": 33390}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[4, "new_changes", 25]`.

fallback_hex: `8b45089c86e0c1c01086e09de91890ffff`

## Record 2675

R3 — ohci1394.sys. Addresses: `{"entry_rva": 16255, "guard_rva": 41088, "native_rva": 41216, "fallback_rva": 41226, "resume_rva": 16260}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 0]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e97a9effff`

## Record 2676

R3 — ohci1394.sys. Addresses: `{"entry_rva": 16344, "guard_rva": 41248, "native_rva": 41376, "fallback_rva": 41386, "resume_rva": 16349}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 1]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e9339effff`

## Record 2677

R3 — ohci1394.sys. Addresses: `{"entry_rva": 16703, "guard_rva": 41408, "native_rva": 41536, "fallback_rva": 41546, "resume_rva": 16708}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 2]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9fa9effff`

## Record 2678

R3 — ohci1394.sys. Addresses: `{"entry_rva": 16794, "guard_rva": 41568, "native_rva": 41696, "fallback_rva": 41706, "resume_rva": 16799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 3]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9b59effff`

## Record 2679

R3 — ohci1394.sys. Addresses: `{"entry_rva": 27042, "guard_rva": 41728, "native_rva": 41856, "fallback_rva": 41866, "resume_rva": 27047}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 4]`.

original_span: `8b45e00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45e00fc8e91dc6ffff`

## Record 2680

R3 — ohci1394.sys. Addresses: `{"entry_rva": 27207, "guard_rva": 41888, "native_rva": 42016, "fallback_rva": 42026, "resume_rva": 27212}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 5]`.

original_span: `8b45e00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45e00fc8e922c6ffff`

## Record 2681

R3 — ohci1394.sys. Addresses: `{"entry_rva": 27705, "guard_rva": 42048, "native_rva": 42176, "fallback_rva": 42186, "resume_rva": 27710}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 6]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e974c7ffff`

## Record 2682

R3 — ohci1394.sys. Addresses: `{"entry_rva": 27734, "guard_rva": 42208, "native_rva": 42336, "fallback_rva": 42346, "resume_rva": 27739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "sites", 7]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9f1c6ffff`

## Record 2683

R3 — ohci1394.sys. Addresses: `{"rva": 16255}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 0]`.

fallback_hex: `8b45f49c86e0c1c01086e09de9699effff`

## Record 2684

R3 — ohci1394.sys. Addresses: `{"rva": 16344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 1]`.

fallback_hex: `8b45f49c86e0c1c01086e09de9229effff`

## Record 2685

R3 — ohci1394.sys. Addresses: `{"rva": 16703}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 2]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9e99effff`

## Record 2686

R3 — ohci1394.sys. Addresses: `{"rva": 16794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 3]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9a49effff`

## Record 2687

R3 — ohci1394.sys. Addresses: `{"rva": 27042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 4]`.

fallback_hex: `8b45e09c86e0c1c01086e09de90cc6ffff`

## Record 2688

R3 — ohci1394.sys. Addresses: `{"rva": 27207}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 5]`.

fallback_hex: `8b45e09c86e0c1c01086e09de911c6ffff`

## Record 2689

R3 — ohci1394.sys. Addresses: `{"rva": 27705}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 6]`.

fallback_hex: `8b450c9c86e0c1c01086e09de963c7ffff`

## Record 2690

R3 — ohci1394.sys. Addresses: `{"rva": 27734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[5, "new_changes", 7]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9e0c6ffff`

## Record 2691

R3 — sbp2port.sys. Addresses: `{"entry_rva": 13828, "guard_rva": 47392, "native_rva": 47520, "fallback_rva": 47530, "resume_rva": 13833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[6, "sites", 0]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e95f7cffff`

## Record 2692

R3 — sbp2port.sys. Addresses: `{"entry_rva": 13853, "guard_rva": 47552, "native_rva": 47680, "fallback_rva": 47690, "resume_rva": 13858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[6, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9d87bffff`

## Record 2693

R3 — sbp2port.sys. Addresses: `{"rva": 13828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[6, "new_changes", 0]`.

fallback_hex: `8b450c9c86e0c1c01086e09de94e7cffff`

## Record 2694

R3 — sbp2port.sys. Addresses: `{"rva": 13853}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[6, "new_changes", 1]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9c77bffff`

## Record 2695

R3 — aha894x.sys. Addresses: `{"entry_rva": 23709, "guard_rva": 48240, "native_rva": 48368, "fallback_rva": 48378, "resume_rva": 23714}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[7, "sites", 0]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9a89fffff`

## Record 2696

R3 — aha894x.sys. Addresses: `{"entry_rva": 23766, "guard_rva": 48400, "native_rva": 48528, "fallback_rva": 48538, "resume_rva": 23771}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[7, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9419fffff`

## Record 2697

R3 — aha894x.sys. Addresses: `{"rva": 23709}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[7, "new_changes", 0]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9979fffff`

## Record 2698

R3 — aha894x.sys. Addresses: `{"rva": 23766}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[7, "new_changes", 1]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9309fffff`

## Record 2699

R3 — qdv.dll. Addresses: `{"entry_rva": 133636, "guard_rva": 688128, "native_rva": 688128, "fallback_rva": 688128, "resume_rva": 133647}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "sites", 0]`.

original_span: `8950048b75f88b0c8e0bcb`
guard_hex: ``
native_hex: `8950048b75f88b0c8e0bcbe9ff89f7ff`

## Record 2700

R3 — qdv.dll. Addresses: `{"entry_rva": 133763, "guard_rva": 688144, "native_rva": 688272, "fallback_rva": 688279, "resume_rva": 133765}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "sites", 1]`.

original_span: `0fc9`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc9e9ee89f7ff`

## Record 2701

R3 — qdv.dll. Addresses: `{"entry_rva": 133777, "guard_rva": 688304, "native_rva": 688304, "fallback_rva": 688304, "resume_rva": 133787}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "sites", 2]`.

original_span: `8b550c8b0a83e902890a`
guard_hex: ``
native_hex: `8b550c8b0a83e902890ae9dc89f7ff`

## Record 2702

R3 — qdv.dll. Addresses: `{"entry_rva": 133872, "guard_rva": 688320, "native_rva": 688448, "fallback_rva": 688455, "resume_rva": 133874}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "sites", 3]`.

original_span: `0fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcae9ab89f7ff`

## Record 2703

R3 — qdv.dll. Addresses: `{"entry_rva": 133956, "guard_rva": 688480, "native_rva": 688608, "fallback_rva": 688618, "resume_rva": 133961}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "sites", 4]`.

original_span: `0f7ee60fce`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0f7ee60fcee95f89f7ff`

## Record 2704

R3 — qdv.dll. Addresses: `{"rva": 133636}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "new_changes", 0]`.

fallback_hex: `8950048b75f88b0c8e0bcbe9ff89f7ff`

## Record 2705

R3 — qdv.dll. Addresses: `{"rva": 133763, "bridge_rva": 133641}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "new_changes", 1]`.

fallback_hex: `9c86e9c1c11086e99de9e089f7ff`

## Record 2706

R3 — qdv.dll. Addresses: `{"rva": 133777}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "new_changes", 2]`.

fallback_hex: `8b550c8b0a83e902890ae9dc89f7ff`

## Record 2707

R3 — qdv.dll. Addresses: `{"rva": 133872, "bridge_rva": 133782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "new_changes", 3]`.

fallback_hex: `9c86f2c1c21086f29de99d89f7ff`

## Record 2708

R3 — qdv.dll. Addresses: `{"rva": 133956}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[8, "new_changes", 4]`.

fallback_hex: `0f7ee69c5089f086e0c1c01086e089c6589de94889f7ff`

## Record 2825

R3 — acpi.sys. Addresses: `{"entry_rva": 9605, "guard_rva": 90608, "native_rva": 90736, "fallback_rva": 90763, "resume_rva": 9623}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[16, "sites", 0]`.

original_span: `8bd083e2fe0fbaea0183d200f00fb11175ee`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb3d`
native_hex: `8bd083e2fe0fbaea0183d200f00fb1110f85eaffffffe90cc3feff`

## Record 2826

R3 — acpi.sys. Addresses: `{"rva": 9605}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[16, "new_changes", 0]`.

fallback_hex: `9cfa8b0189c283e2fe0fbaea0183d20052871189d05a39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de9d3c2feff`

## Record 2852

R3 — not identified in this record. Addresses: `{"offset": "0x20e65"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[9, "sites", 0]`.

instruction: `bswap edi`

## Record 2853

R3 — ctndw.vxd. Addresses: `{"offset": "0x5b00"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[10, "sites", 0]`.

instruction: `bswap eax`

## Record 2854

R3 — ctndw.vxd. Addresses: `{"offset": "0x6aac"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[10, "sites", 1]`.

instruction: `bswap eax`

## Record 2855

R3 — ctndw.vxd. Addresses: `{"offset": "0x6efa"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[10, "sites", 2]`.

instruction: `bswap eax`

## Record 2856

R3 — octk32.vxd. Addresses: `{"offset": "0x32bb"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[11, "sites", 0]`.

instruction: `bswap eax`

## Record 2857

R3 — octk32.vxd. Addresses: `{"offset": "0x3b9f"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[11, "sites", 1]`.

instruction: `bswap eax`

## Record 2858

R3 — octk32.vxd. Addresses: `{"offset": "0x3c03"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[11, "sites", 2]`.

instruction: `bswap eax`

## Record 2859

R3 — octk32.vxd. Addresses: `{"offset": "0x3e05"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[11, "sites", 3]`.

instruction: `bswap esp`

## Record 2860

R3 — octk32.vxd. Addresses: `{"offset": "0x6365"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[11, "sites", 4]`.

instruction: `bswap eax`

## Record 2861

R3 — smc8100w.vxd. Addresses: `{"offset": "0xdae1"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[12, "sites", 0]`.

instruction: `bswap edx`

## Record 2862

R3 — smc8100w.vxd. Addresses: `{"offset": "0xdf57"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[12, "sites", 1]`.

instruction: `bswap edx`

## Record 2863

R3 — t20n3.vxd. Addresses: `{"offset": "0x24d0"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[13, "sites", 0]`.

instruction: `bswap eax`

## Record 2864

R3 — t20n3.vxd. Addresses: `{"offset": "0x24e4"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[13, "sites", 1]`.

instruction: `bswap eax`

## Record 2865

R3 — t20n3.vxd. Addresses: `{"offset": "0x2b06"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[13, "sites", 2]`.

instruction: `bswap eax`

## Record 2866

R3 — t20n3.vxd. Addresses: `{"offset": "0x2fdc"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[13, "sites", 3]`.

instruction: `bswap eax`

## Record 2867

R3 — t30n3.vxd. Addresses: `{"offset": "0x2430"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[14, "sites", 0]`.

instruction: `bswap eax`

## Record 2868

R3 — t30n3.vxd. Addresses: `{"offset": "0x2444"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[14, "sites", 1]`.

instruction: `bswap eax`

## Record 2869

R3 — t30n3.vxd. Addresses: `{"offset": "0x2a66"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[14, "sites", 2]`.

instruction: `bswap eax`

## Record 2870

R3 — t30n3.vxd. Addresses: `{"offset": "0x2f3c"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[14, "sites", 3]`.

instruction: `bswap eax`

## Record 2871

R3 — ntkern.vxd. Addresses: `{"offset": "0xe7b3"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[15, "sites", 0]`.

instruction: `bswap eax`

## Record 2872

R3 — ntkern.vxd. Addresses: `{"offset": "0xe7ba"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[15, "sites", 1]`.

instruction: `bswap edx`

## Record 2873

R3 — ntkern.vxd. Addresses: `{"offset": "0xe7bc"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[15, "sites", 2]`.

instruction: `bswap eax`

## Record 2874

R3 — vpicd.vxd. Addresses: `{"offset": "0x62"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[16, "sites", 0]`.

instruction: `bswap ebp`

## Record 2875

R3 — vpicd.vxd. Addresses: `{"offset": "0x314"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[16, "sites", 1]`.

instruction: `bswap ebp`

## Record 2876

R3 — vtdapi.vxd. Addresses: `{"offset": "0x1f1"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[17, "sites", 0]`.

instruction: `bswap ebp`

## Record 2877

R3 — unimodem.vxd. Addresses: `{"offset": "0x3df"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[18, "sites", 0]`.

instruction: `bswap ebp`

## Record 2902

R4 — acpi.sys. Addresses: `{"head": 1548, "entry_rva": 1548, "guard_rva": 94464, "native_rva": 94592, "fallback_rva": 94602, "native_resume_rva": 1553, "resume_rva": 1572}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[1, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9d06201008945fcff15205d01003945fc75e8`
fallback_hex: `9cfab9d06201008b0189c209daf009198945fc9d3945fce97e94feff`
body: `pushfd;cli;mov ecx,90832;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e98794feff`

## Record 2915

R4 — acpi.sys. Addresses: `{"head": "0x60c", "CAS_call": "0x619"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 1]`.

operation: `LOCK OR`

## Record 2928

R4 — acpi.sys. Addresses: `{"head": "0x60c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 1]`.

operation: `LOCK OR`

## Record 3254

R5 — VGA.DRV. Addresses: `{"offset": "0x793"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 3255

R5 — VGA.DRV. Addresses: `{"offset": "0x7ec"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3256

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3257

R5 — VGA.DRV. Addresses: `{"offset": "0x7ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3258

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3259

R5 — VGA.DRV. Addresses: `{"offset": "0x7f0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3260

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3261

R5 — VGA.DRV. Addresses: `{"offset": "0x7f2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3262

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3263

R5 — VGA.DRV. Addresses: `{"offset": "0x7f6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3264

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3265

R5 — VGA.DRV. Addresses: `{"offset": "0x7f8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3266

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3267

R5 — VGA.DRV. Addresses: `{"offset": "0x7fa"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3268

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3269

R5 — VGA.DRV. Addresses: `{"offset": "0x7fc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3270

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3271

R5 — VGA.DRV. Addresses: `{"offset": "0x84d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3272

R5 — VGA.DRV. Addresses: `{"offset": "0x864"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3273

R5 — VGA.DRV. Addresses: `{"offset": "0x924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3274

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3275

R5 — VGA.DRV. Addresses: `{"offset": "0x926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3276

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3277

R5 — VGA.DRV. Addresses: `{"offset": "0xb8c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3278

R5 — VGA.DRV. Addresses: `{"offset": "0xb90"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3279

R5 — VGA.DRV. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3280

R5 — VGA.DRV. Addresses: `{"offset": "0xc23"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3281

R5 — VGA.DRV. Addresses: `{"offset": "0xbb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3282

R5 — VGA.DRV. Addresses: `{"offset": "0xc34"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3283

R5 — VGA.DRV. Addresses: `{"offset": "0xc8e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3284

R5 — VGA.DRV. Addresses: `{"offset": "0xc99"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3285

R5 — VGA.DRV. Addresses: `{"offset": "0xc7c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3286

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3287

R5 — VGA.DRV. Addresses: `{"offset": "0xeb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3288

R5 — VGA.DRV. Addresses: `{"offset": "0xed9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3289

R5 — VGA.DRV. Addresses: `{"offset": "0xede"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3290

R5 — VGA.DRV. Addresses: `{"offset": "0x1177"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3291

R5 — VGA.DRV. Addresses: `{"offset": "0x118f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3292

R5 — VGA.DRV. Addresses: `{"offset": "0x1165"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3293

R5 — VGA.DRV. Addresses: `{"offset": "0x11f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 3294

R5 — VGA.DRV. Addresses: `{"offset": "0x13d1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3295

R5 — VGA.DRV. Addresses: `{"offset": "0x14d5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3296

R5 — VGA.DRV. Addresses: `{"offset": "0x1476"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3297

R5 — VGA.DRV. Addresses: `{"offset": "0x141b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3298

R5 — VGA.DRV. Addresses: `{"offset": "0x1841"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3299

R5 — VGA.DRV. Addresses: `{"offset": "0x1845"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3300

R5 — VGA.DRV. Addresses: `{"offset": "0x184d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3301

R5 — VGA.DRV. Addresses: `{"offset": "0x184f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3302

R5 — VGA.DRV. Addresses: `{"offset": "0x189b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3303

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3304

R5 — VGA.DRV. Addresses: `{"offset": "0x189f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3305

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3306

R5 — VGA.DRV. Addresses: `{"offset": "0x18a4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3307

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3308

R5 — VGA.DRV. Addresses: `{"offset": "0x18a6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3309

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3310

R5 — VGA.DRV. Addresses: `{"offset": "0x1924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3311

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3312

R5 — VGA.DRV. Addresses: `{"offset": "0x1926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3313

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3314

R5 — VGA.DRV. Addresses: `{"offset": "0x1928"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3315

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3316

R5 — VGA.DRV. Addresses: `{"offset": "0x192a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3317

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3318

R5 — VGA.DRV. Addresses: `{"offset": "0x19a0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3319

R5 — VGA.DRV. Addresses: `{"offset": "0x19a2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3320

R5 — VGA.DRV. Addresses: `{"offset": "0x1a02"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3321

R5 — VGA.DRV. Addresses: `{"offset": "0x1a04"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3322

R5 — VGA.DRV. Addresses: `{"offset": "0x1a22"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3323

R5 — VGA.DRV. Addresses: `{"offset": "0x2893"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3324

R5 — VGA.DRV. Addresses: `{"offset": "0x9d8"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3325

R5 — VGA.DRV. Addresses: `{"offset": "0x9dd"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3326

R5 — VGA.DRV. Addresses: `{"offset": "0xbb6"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3327

R5 — VGA.DRV. Addresses: `{"offset": "0xbbb"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3328

R5 — VGA.DRV. Addresses: `{"offset": "0xca3"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3329

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3330

R5 — VGA.DRV. Addresses: `{"offset": "0xca7"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3331

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3332

R5 — VGA.DRV. Addresses: `{"offset": "0x9a"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3333

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3334

R5 — VGA.DRV. Addresses: `{"offset": "0x9c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3335

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3336

R5 — VGA.DRV. Addresses: `{"offset": "0x282"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3337

R5 — VGA.DRV. Addresses: `{"offset": "0x284"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 40]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3338

R5 — VGA.DRV. Addresses: `{"offset": "0x39c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 41]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3339

R5 — VGA.DRV. Addresses: `{"offset": "0x39e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3340

R5 — VGA.DRV. Addresses: `{"offset": "0x3ab"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 42]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3341

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3342

R5 — VGA.DRV. Addresses: `{"offset": "0x3ad"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 43]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3343

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3344

R5 — VGA.DRV. Addresses: `{"offset": "0x3af"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3345

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3346

R5 — VGA.DRV. Addresses: `{"offset": "0x3dc"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3347

R5 — VGA.DRV. Addresses: `{"offset": "0x3ea"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3348

R5 — VGA.DRV. Addresses: `{"offset": "0x40e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3349

R5 — VGA.DRV. Addresses: `{"offset": "0x41c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3350

R5 — VGA.DRV. Addresses: `{"offset": "0x43b"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 47]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3351

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3352

R5 — VGA.DRV. Addresses: `{"offset": "0x43d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 48]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3353

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3354

R5 — VGA.DRV. Addresses: `{"offset": "0x43f"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3355

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3356

R5 — VGA.DRV. Addresses: `{"offset": "0x441"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 50]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3357

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3358

R5 — VGA.DRV. Addresses: `{"offset": "0x461"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 51]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3359

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3360

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 51, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3361

R5 — VGA.DRV. Addresses: `{"offset": "0x463"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 52]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3362

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3363

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 52, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3364

R5 — VGA.DRV. Addresses: `{"offset": "0x465"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 53]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3365

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3366

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 53, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3367

R5 — VGA.DRV. Addresses: `{"offset": "0x472"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 54]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3368

R5 — VGA.DRV. Addresses: `{"offset": "0x476"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3369

R5 — VGA.DRV. Addresses: `{"offset": "0x471"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 3370

R5 — VGA.DRV. Addresses: `{"offset": "0x1db"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 55]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3371

R5 — VGA.DRV. Addresses: `{"offset": "0x92e"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3372

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3373

R5 — VGA.DRV. Addresses: `{"offset": "0x930"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3374

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3375

R5 — VGA.DRV. Addresses: `{"offset": "0x957"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3376

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3377

R5 — VGA.DRV. Addresses: `{"offset": "0x959"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 59]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3378

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3379

R5 — VGA.DRV. Addresses: `{"offset": "0x95b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 60]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3380

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3381

R5 — VGA.DRV. Addresses: `{"offset": "0x1c1"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 61]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3382

R5 — VGA.DRV. Addresses: `{"offset": "0x1d4"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3383

R5 — VGA.DRV. Addresses: `{"offset": "0x1ae"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3384

R5 — VGA.DRV. Addresses: `{"offset": "0x1b0"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3385

R5 — VGA.DRV. Addresses: `{"offset": "0x27d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 64]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3386

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3387

R5 — VGA.DRV. Addresses: `{"offset": "0x27f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 65]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3388

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3389

R5 — VGA.DRV. Addresses: `{"offset": "0x281"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 66]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3390

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3391

R5 — VGA.DRV. Addresses: `{"offset": "0x283"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3392

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3393

R5 — VGA.DRV. Addresses: `{"offset": "0x28b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 68]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3394

R5 — VGA.DRV. Addresses: `{"offset": "0x28d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3395

R5 — VGA.DRV. Addresses: `{"offset": "0x35a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3396

R5 — VGA.DRV. Addresses: `{"offset": "0x517"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 70]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3397

R5 — VGA.DRV. Addresses: `{"offset": "0x519"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3398

R5 — VGA.DRV. Addresses: `{"offset": "0x1008"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 71]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3399

R5 — VGA.DRV. Addresses: `{"offset": "0x165b"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 72]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3400

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3401

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3402

R5 — VGA.DRV. Addresses: `{"offset": "0x166c"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 73]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3403

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3404

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[2, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3405

R5 — vga.drv. Addresses: `{"offset": "0x777"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 3406

R5 — vga.drv. Addresses: `{"offset": "0x7d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3407

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3408

R5 — vga.drv. Addresses: `{"offset": "0x7d2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3409

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3410

R5 — vga.drv. Addresses: `{"offset": "0x7d4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3411

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3412

R5 — vga.drv. Addresses: `{"offset": "0x7d6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3413

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3414

R5 — vga.drv. Addresses: `{"offset": "0x7da"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3415

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3416

R5 — vga.drv. Addresses: `{"offset": "0x7dc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3417

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3418

R5 — vga.drv. Addresses: `{"offset": "0x7de"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3419

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3420

R5 — vga.drv. Addresses: `{"offset": "0x7e0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3421

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3422

R5 — vga.drv. Addresses: `{"offset": "0x831"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3423

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3424

R5 — vga.drv. Addresses: `{"offset": "0x908"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3425

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3426

R5 — vga.drv. Addresses: `{"offset": "0x90a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3427

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3428

R5 — vga.drv. Addresses: `{"offset": "0xb62"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3429

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3430

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3431

R5 — vga.drv. Addresses: `{"offset": "0xbf9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3432

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3433

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3434

R5 — vga.drv. Addresses: `{"offset": "0xc64"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3435

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3436

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3437

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3438

R5 — vga.drv. Addresses: `{"offset": "0xe93"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3439

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3440

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3441

R5 — vga.drv. Addresses: `{"offset": "0x1151"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3442

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3443

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3444

R5 — vga.drv. Addresses: `{"offset": "0x11cd"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 3445

R5 — vga.drv. Addresses: `{"offset": "0x13ad"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3446

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3447

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3448

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3449

R5 — vga.drv. Addresses: `{"offset": "0x180f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3450

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3451

R5 — vga.drv. Addresses: `{"offset": "0x181b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3452

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3453

R5 — vga.drv. Addresses: `{"offset": "0x1869"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3454

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3455

R5 — vga.drv. Addresses: `{"offset": "0x186d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3456

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3457

R5 — vga.drv. Addresses: `{"offset": "0x1872"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3458

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3459

R5 — vga.drv. Addresses: `{"offset": "0x1874"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3460

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3461

R5 — vga.drv. Addresses: `{"offset": "0x18f1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3462

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3463

R5 — vga.drv. Addresses: `{"offset": "0x18f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3464

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3465

R5 — vga.drv. Addresses: `{"offset": "0x18f5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3466

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3467

R5 — vga.drv. Addresses: `{"offset": "0x18f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3468

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3469

R5 — vga.drv. Addresses: `{"offset": "0x196c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3470

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3471

R5 — vga.drv. Addresses: `{"offset": "0x19ce"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3472

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3473

R5 — vga.drv. Addresses: `{"offset": "0x19ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3474

R5 — vga.drv. Addresses: `{"offset": "0x28c8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3475

R5 — vga.drv. Addresses: `{"offset": "0xa4f"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3476

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3477

R5 — vga.drv. Addresses: `{"offset": "0xc2d"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3478

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3479

R5 — vga.drv. Addresses: `{"offset": "0xd1a"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3480

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3481

R5 — vga.drv. Addresses: `{"offset": "0xd1e"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3482

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3483

R5 — vga.drv. Addresses: `{"offset": "0x1d8"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3484

R5 — vga.drv. Addresses: `{"offset": "0x92a"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3485

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3486

R5 — vga.drv. Addresses: `{"offset": "0x92c"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3487

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3488

R5 — vga.drv. Addresses: `{"offset": "0x953"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 40]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3489

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3490

R5 — vga.drv. Addresses: `{"offset": "0x955"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 41]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3491

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3492

R5 — vga.drv. Addresses: `{"offset": "0x957"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3493

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3494

R5 — vga.drv. Addresses: `{"offset": "0x1bf"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 43]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3495

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3496

R5 — vga.drv. Addresses: `{"offset": "0x1ac"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3497

R5 — vga.drv. Addresses: `{"offset": "0x1ae"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 45]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3498

R5 — vga.drv. Addresses: `{"offset": "0x27b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 46]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3499

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3500

R5 — vga.drv. Addresses: `{"offset": "0x27d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 47]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3501

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3502

R5 — vga.drv. Addresses: `{"offset": "0x27f"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 48]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3503

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3504

R5 — vga.drv. Addresses: `{"offset": "0x281"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3505

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3506

R5 — vga.drv. Addresses: `{"offset": "0x289"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 50]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3507

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3508

R5 — vga.drv. Addresses: `{"offset": "0x358"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 51]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3509

R5 — vga.drv. Addresses: `{"offset": "0x515"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3510

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3511

R5 — vga.drv. Addresses: `{"offset": "0x1001"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3512

R5 — vga.drv. Addresses: `{"offset": "0x1671"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3513

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3514

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3515

R5 — vga.drv. Addresses: `{"offset": "0x1682"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 55]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3516

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3517

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 55, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3518

R5 — vga.drv. Addresses: `{"offset": "0x99"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3519

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3520

R5 — vga.drv. Addresses: `{"offset": "0x9b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3521

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3522

R5 — vga.drv. Addresses: `{"offset": "0x27c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 58]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3523

R5 — vga.drv. Addresses: `{"offset": "0x27e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 59]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3524

R5 — vga.drv. Addresses: `{"offset": "0x395"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 60]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3525

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3526

R5 — vga.drv. Addresses: `{"offset": "0x3a4"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 61]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3527

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3528

R5 — vga.drv. Addresses: `{"offset": "0x3a6"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3529

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3530

R5 — vga.drv. Addresses: `{"offset": "0x3a8"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3531

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 63, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3532

R5 — vga.drv. Addresses: `{"offset": "0x3d5"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 64]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3533

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3534

R5 — vga.drv. Addresses: `{"offset": "0x407"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 65]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3535

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3536

R5 — vga.drv. Addresses: `{"offset": "0x434"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 66]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3537

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3538

R5 — vga.drv. Addresses: `{"offset": "0x436"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3539

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3540

R5 — vga.drv. Addresses: `{"offset": "0x438"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 68]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3541

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3542

R5 — vga.drv. Addresses: `{"offset": "0x43a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3543

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 69, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3544

R5 — vga.drv. Addresses: `{"offset": "0x45a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 70]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3545

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3546

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 70, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3547

R5 — vga.drv. Addresses: `{"offset": "0x45c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 71]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3548

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 71, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3549

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 71, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3550

R5 — vga.drv. Addresses: `{"offset": "0x45e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 72]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3551

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3552

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3553

R5 — vga.drv. Addresses: `{"offset": "0x46b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 73]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3554

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3555

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[3, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 3998

R5 — vga.drv. Addresses: `{"offset": "0x7d0", "file_offset": 3344}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3999

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 0, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4000

R5 — vga.drv. Addresses: `{"offset": "0x7d2", "file_offset": 3346}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4001

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4002

R5 — vga.drv. Addresses: `{"offset": "0x7d4", "file_offset": 3348}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4003

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4004

R5 — vga.drv. Addresses: `{"offset": "0x7d6", "file_offset": 3350}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4005

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4006

R5 — vga.drv. Addresses: `{"offset": "0x7da", "file_offset": 3354}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 4]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4007

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4008

R5 — vga.drv. Addresses: `{"offset": "0x7dc", "file_offset": 3356}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4009

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4010

R5 — vga.drv. Addresses: `{"offset": "0x7de", "file_offset": 3358}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4011

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4012

R5 — vga.drv. Addresses: `{"offset": "0x7e0", "file_offset": 3360}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4013

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4014

R5 — vga.drv. Addresses: `{"offset": "0x831", "file_offset": 3441}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 8]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4015

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 4016

R5 — vga.drv. Addresses: `{"offset": "0x908", "file_offset": 3656}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 9]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4017

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 4018

R5 — vga.drv. Addresses: `{"offset": "0x90a", "file_offset": 3658}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4019

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 4020

R5 — vga.drv. Addresses: `{"offset": "0xb62", "file_offset": 4258}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 11]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4021

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 4022

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 11, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 4023

R5 — vga.drv. Addresses: `{"offset": "0xbf9", "file_offset": 4409}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4024

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 4025

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 4026

R5 — vga.drv. Addresses: `{"offset": "0xc64", "file_offset": 4516}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4027

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 4028

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 4029

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 13, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 4030

R5 — vga.drv. Addresses: `{"offset": "0xe93", "file_offset": 5075}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 14]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4031

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 4032

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 4033

R5 — vga.drv. Addresses: `{"offset": "0x1151", "file_offset": 5777}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 15]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4034

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 4035

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 4036

R5 — vga.drv. Addresses: `{"offset": "0x13ad", "file_offset": 6381}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 16]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4037

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 4038

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 4039

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 16, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 4040

R5 — vga.drv. Addresses: `{"offset": "0x180f", "file_offset": 7503}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 17]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4041

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 17, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 4042

R5 — vga.drv. Addresses: `{"offset": "0x181b", "file_offset": 7515}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 18]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4043

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 4044

R5 — vga.drv. Addresses: `{"offset": "0x1869", "file_offset": 7593}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 19]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 4045

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 4046

R5 — vga.drv. Addresses: `{"offset": "0x186d", "file_offset": 7597}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 20]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4047

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 4048

R5 — vga.drv. Addresses: `{"offset": "0x1872", "file_offset": 7602}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 21]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4049

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4050

R5 — vga.drv. Addresses: `{"offset": "0x1874", "file_offset": 7604}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 22]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4051

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4052

R5 — vga.drv. Addresses: `{"offset": "0x18f1", "file_offset": 7729}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 23]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4053

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4054

R5 — vga.drv. Addresses: `{"offset": "0x18f3", "file_offset": 7731}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 24]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4055

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4056

R5 — vga.drv. Addresses: `{"offset": "0x18f5", "file_offset": 7733}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4057

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4058

R5 — vga.drv. Addresses: `{"offset": "0x18f7", "file_offset": 7735}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4059

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4060

R5 — vga.drv. Addresses: `{"offset": "0x196c", "file_offset": 7852}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 27]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4061

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4062

R5 — vga.drv. Addresses: `{"offset": "0x19ce", "file_offset": 7950}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 28]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4063

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4064

R5 — vga.drv. Addresses: `{"offset": "0xa4f", "file_offset": 16975}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 29]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4065

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4066

R5 — vga.drv. Addresses: `{"offset": "0xc2d", "file_offset": 17453}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 30]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4067

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4068

R5 — vga.drv. Addresses: `{"offset": "0xd1a", "file_offset": 17690}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4069

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 31, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4070

R5 — vga.drv. Addresses: `{"offset": "0xd1e", "file_offset": 17694}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4071

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 32, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4072

R5 — vga.drv. Addresses: `{"offset": "0x92a", "file_offset": 26666}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4073

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 4074

R5 — vga.drv. Addresses: `{"offset": "0x92c", "file_offset": 26668}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 34]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4075

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 4076

R5 — vga.drv. Addresses: `{"offset": "0x953", "file_offset": 26707}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 35]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4077

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4078

R5 — vga.drv. Addresses: `{"offset": "0x955", "file_offset": 26709}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 36]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4079

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4080

R5 — vga.drv. Addresses: `{"offset": "0x957", "file_offset": 26711}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 37]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4081

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4082

R5 — vga.drv. Addresses: `{"offset": "0x1bf", "file_offset": 29279}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 38]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4083

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 4084

R5 — vga.drv. Addresses: `{"offset": "0x27b", "file_offset": 30331}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 39]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4085

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4086

R5 — vga.drv. Addresses: `{"offset": "0x27d", "file_offset": 30333}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 40]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4087

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4088

R5 — vga.drv. Addresses: `{"offset": "0x27f", "file_offset": 30335}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 41]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4089

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4090

R5 — vga.drv. Addresses: `{"offset": "0x281", "file_offset": 30337}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4091

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4092

R5 — vga.drv. Addresses: `{"offset": "0x289", "file_offset": 30345}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 43]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4093

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4094

R5 — vga.drv. Addresses: `{"offset": "0x515", "file_offset": 30997}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4095

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 4096

R5 — vga.drv. Addresses: `{"offset": "0x1671", "file_offset": 37009}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4097

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 4098

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 45, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 4099

R5 — vga.drv. Addresses: `{"offset": "0x1682", "file_offset": 37026}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4100

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 4101

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 46, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 4102

R5 — vga.drv. Addresses: `{"offset": "0x99", "file_offset": 39257}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 47]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4103

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 4104

R5 — vga.drv. Addresses: `{"offset": "0x9b", "file_offset": 39259}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 48]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4105

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 4106

R5 — vga.drv. Addresses: `{"offset": "0x395", "file_offset": 40021}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 49]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4107

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 4108

R5 — vga.drv. Addresses: `{"offset": "0x3a4", "file_offset": 40036}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 50]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4109

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4110

R5 — vga.drv. Addresses: `{"offset": "0x3a6", "file_offset": 40038}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 51]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4111

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4112

R5 — vga.drv. Addresses: `{"offset": "0x3a8", "file_offset": 40040}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4113

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4114

R5 — vga.drv. Addresses: `{"offset": "0x3d5", "file_offset": 40085}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4115

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 4116

R5 — vga.drv. Addresses: `{"offset": "0x407", "file_offset": 40135}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4117

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 4118

R5 — vga.drv. Addresses: `{"offset": "0x434", "file_offset": 40180}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 55]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4119

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4120

R5 — vga.drv. Addresses: `{"offset": "0x436", "file_offset": 40182}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 56]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4121

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4122

R5 — vga.drv. Addresses: `{"offset": "0x438", "file_offset": 40184}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 57]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4123

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4124

R5 — vga.drv. Addresses: `{"offset": "0x43a", "file_offset": 40186}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4125

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4126

R5 — vga.drv. Addresses: `{"offset": "0x45a", "file_offset": 40218}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 59]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4127

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4128

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 59, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4129

R5 — vga.drv. Addresses: `{"offset": "0x45c", "file_offset": 40220}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 60]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4130

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4131

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 60, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4132

R5 — vga.drv. Addresses: `{"offset": "0x45e", "file_offset": 40222}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 61]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4133

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4134

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 61, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4135

R5 — vga.drv. Addresses: `{"offset": "0x46b", "file_offset": 40235}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 62]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4136

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 4137

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[1, "sites", 62, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 5460

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 126225, "old_guard_rva": 872448, "old_fallback_rva": 856064, "resume_rva": 126231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports/XADD/build.json`; JSON path `[1, "sites", 0]`.

bytes: `e9ea620b0090`
replacement: `f001410033c0`

## Record 5462

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[0, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5463

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[0, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5464

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[0, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5475

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[0, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5476

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[0, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5477

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[0, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5485

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1548, "entry_rva": 1548, "guard_rva": 94464, "native_rva": 94592, "fallback_rva": 94602, "native_resume_rva": 1553, "resume_rva": 1572}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[4, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9d06201008945fcff15205d01003945fc75e8`
fallback_hex: `9cfab9d06201008b0189c209daf009198945fc9d3945fce97e94feff`
body: `pushfd;cli;mov ecx,90832;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e98794feff`

## Record 5488

R6 through R6e; exact final scope is identified in source — WBEMCOMN.DLL. Addresses: `{"rva": 126225, "old_guard_rva": 872448, "old_fallback_rva": 856064, "resume_rva": 126231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[7, "sites", 0]`.

bytes: `e9ea620b0090`
replacement: `f001410033c0`

## Record 5508

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 914, "guard_rva": 58448, "native_rva": 58576, "fallback_rva": 58586, "resume_rva": 919}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 0]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9bd1effff`

## Record 5509

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 996, "guard_rva": 58608, "native_rva": 58736, "fallback_rva": 58746, "resume_rva": 1001}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 1]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e96f1effff`

## Record 5510

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11009, "guard_rva": 58768, "native_rva": 58896, "fallback_rva": 58906, "resume_rva": 11014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 2]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e9ec44ffff`

## Record 5511

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12028, "guard_rva": 59104, "native_rva": 59232, "fallback_rva": 59242, "resume_rva": 12033}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 3]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e99747ffff`

## Record 5512

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12055, "guard_rva": 59264, "native_rva": 59392, "fallback_rva": 59402, "resume_rva": 12060}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 4]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e91247ffff`

## Record 5513

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12181, "guard_rva": 59600, "native_rva": 59728, "fallback_rva": 59738, "resume_rva": 12186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 5]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94046ffff`

## Record 5514

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12271, "guard_rva": 59936, "native_rva": 60064, "fallback_rva": 60074, "resume_rva": 12276}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 6]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94a45ffff`

## Record 5515

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12339, "guard_rva": 60288, "native_rva": 60416, "fallback_rva": 60426, "resume_rva": 12344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 7]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92e44ffff`

## Record 5516

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18170, "guard_rva": 60448, "native_rva": 60576, "fallback_rva": 60586, "resume_rva": 18175}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 8]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9555affff`

## Record 5517

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18248, "guard_rva": 60608, "native_rva": 60736, "fallback_rva": 60746, "resume_rva": 18253}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 9]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9035affff`

## Record 5518

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 23926, "guard_rva": 60768, "native_rva": 60896, "fallback_rva": 60906, "resume_rva": 23931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 10]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9916fffff`

## Record 5519

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 24557, "guard_rva": 60928, "native_rva": 61056, "fallback_rva": 61066, "resume_rva": 24562}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 11]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96871ffff`

## Record 5520

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 31520, "guard_rva": 61088, "native_rva": 61216, "fallback_rva": 61226, "resume_rva": 31525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fb8bffff`

## Record 5521

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 31965, "guard_rva": 61248, "native_rva": 61376, "fallback_rva": 61386, "resume_rva": 31970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 13]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e9188dffff`

## Record 5522

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33268, "guard_rva": 61408, "native_rva": 61536, "fallback_rva": 61546, "resume_rva": 33273}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f91ffff`

## Record 5523

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33284, "guard_rva": 61568, "native_rva": 61696, "fallback_rva": 61706, "resume_rva": 33289}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9ff90ffff`

## Record 5524

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33366, "guard_rva": 61728, "native_rva": 61856, "fallback_rva": 61866, "resume_rva": 33371}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9b190ffff`

## Record 5525

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33390, "guard_rva": 61888, "native_rva": 62016, "fallback_rva": 62026, "resume_rva": 33395}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[10, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92990ffff`

## Record 5546

R6 through R6e; exact final scope is identified in source — ACPI.SYS. Addresses: `{"source_block_rva": 1548, "resume_rva": 1572, "init_rva": 86913, "original_init_rva": 78416}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[1]`.


## Record 5547

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1548, "entry_rva": 1548, "guard_rva": 94464, "native_rva": 94592, "fallback_rva": 94602, "native_resume_rva": 1553, "resume_rva": 1572}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[1, "site"]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9d06201008945fcff15205d01003945fc75e8`
fallback_hex: `9cfab9d06201008b0189c209daf009198945fc9d3945fce97e94feff`
body: `pushfd;cli;mov ecx,90832;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e98794feff`

## Record 5568

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 914, "guard_rva": 58448, "native_rva": 58576, "fallback_rva": 58586, "resume_rva": 919}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 0]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9bd1effff`

## Record 5569

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 996, "guard_rva": 58608, "native_rva": 58736, "fallback_rva": 58746, "resume_rva": 1001}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 1]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e96f1effff`

## Record 5570

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 11009, "guard_rva": 58768, "native_rva": 58896, "fallback_rva": 58906, "resume_rva": 11014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 2]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e9ec44ffff`

## Record 5571

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12028, "guard_rva": 59104, "native_rva": 59232, "fallback_rva": 59242, "resume_rva": 12033}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 3]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e99747ffff`

## Record 5572

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12055, "guard_rva": 59264, "native_rva": 59392, "fallback_rva": 59402, "resume_rva": 12060}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 4]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e91247ffff`

## Record 5573

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12181, "guard_rva": 59600, "native_rva": 59728, "fallback_rva": 59738, "resume_rva": 12186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 5]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94046ffff`

## Record 5574

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12271, "guard_rva": 59936, "native_rva": 60064, "fallback_rva": 60074, "resume_rva": 12276}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 6]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94a45ffff`

## Record 5575

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 12339, "guard_rva": 60288, "native_rva": 60416, "fallback_rva": 60426, "resume_rva": 12344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 7]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92e44ffff`

## Record 5576

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18170, "guard_rva": 60448, "native_rva": 60576, "fallback_rva": 60586, "resume_rva": 18175}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 8]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9555affff`

## Record 5577

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 18248, "guard_rva": 60608, "native_rva": 60736, "fallback_rva": 60746, "resume_rva": 18253}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 9]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9035affff`

## Record 5578

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 23926, "guard_rva": 60768, "native_rva": 60896, "fallback_rva": 60906, "resume_rva": 23931}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 10]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9916fffff`

## Record 5579

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 24557, "guard_rva": 60928, "native_rva": 61056, "fallback_rva": 61066, "resume_rva": 24562}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 11]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96871ffff`

## Record 5580

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 31520, "guard_rva": 61088, "native_rva": 61216, "fallback_rva": 61226, "resume_rva": 31525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9fb8bffff`

## Record 5581

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 31965, "guard_rva": 61248, "native_rva": 61376, "fallback_rva": 61386, "resume_rva": 31970}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 13]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e9188dffff`

## Record 5582

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33268, "guard_rva": 61408, "native_rva": 61536, "fallback_rva": 61546, "resume_rva": 33273}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f91ffff`

## Record 5583

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33284, "guard_rva": 61568, "native_rva": 61696, "fallback_rva": 61706, "resume_rva": 33289}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9ff90ffff`

## Record 5584

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33366, "guard_rva": 61728, "native_rva": 61856, "fallback_rva": 61866, "resume_rva": 33371}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9b190ffff`

## Record 5585

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 33390, "guard_rva": 61888, "native_rva": 62016, "fallback_rva": 62026, "resume_rva": 33395}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[1, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92990ffff`

## Record 5605

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 126225, "old_guard_rva": 872448, "old_fallback_rva": 856064, "resume_rva": 126231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/xadd/build.json`; JSON path `[1, "sites", 0]`.

bytes: `e9ea620b0090`
replacement: `f001410033c0`

## Record 5811

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"original_entry_rva": 2629, "initializer_rva": 21504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[1]`.

bytes: `31744`

## Record 5812

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 8950, "instruction_rva": 8952}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[1, "sites", 0]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5813

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 9299, "instruction_rva": 9301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[1, "sites", 1]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5896

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 17, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5897

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 17, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5898

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 17, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5899

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 17, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5900

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 18, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5901

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 18, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5902

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 18, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5903

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 18, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5904

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 19, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5905

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 19, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5906

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 19, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5907

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 19, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5908

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 20, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5909

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 20, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5910

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 20, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5911

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 20, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5912

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 21, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5913

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 21, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5914

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 21, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5915

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 21, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5916

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 22, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5917

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 22, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5918

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106612}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 22, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5919

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 106614}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 22, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5920

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 23, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5921

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 23, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5922

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 23, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5923

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 24, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5924

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 24, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5925

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 24, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5926

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 25, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5927

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 25, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5928

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 25, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5929

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 26, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5930

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 26, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5931

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 26, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5932

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 27, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5933

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 27, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5934

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 27, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5935

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55381}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 28, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5936

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 28, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5937

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 28, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5938

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 29, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5939

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 29, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5940

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 29, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5941

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 30, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5942

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 30, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5943

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 30, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5944

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 31, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5945

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 31, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5946

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 31, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5947

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 32, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5948

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 32, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5949

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 32, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5950

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 33, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5951

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 33, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5952

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 33, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5953

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53298}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 34, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5954

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53300}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 34, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5955

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53306}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 34, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6091

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 72, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6092

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 72, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6093

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 72, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6094

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 72, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6095

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 72, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6096

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 73, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6097

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 73, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6098

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 73, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6099

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 73, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6100

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 73, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6101

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 74, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6102

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 74, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6103

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 74, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6104

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 74, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6105

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 74, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6106

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 75, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6107

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 75, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6108

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 75, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6109

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 75, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6110

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 75, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6111

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 76, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6112

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 76, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6113

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 76, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6114

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 76, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6115

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 76, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6116

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 77, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6117

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 77, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6118

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 77, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6119

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 77, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6120

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 77, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6121

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 78, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6122

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 78, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6123

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 78, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6124

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 78, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6125

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 78, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6126

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 79, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6127

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 79, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6128

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 79, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6129

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 79, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6130

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 79, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6131

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 80, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6132

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 80, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6133

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 80, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6134

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 80, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6135

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 80, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6136

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 81, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6137

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 81, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6138

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 81, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6139

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 81, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6140

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 81, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6141

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 82, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6142

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 82, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6143

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 82, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6144

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 82, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6145

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 82, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6146

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 83, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6147

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 83, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6148

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 83, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6149

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 83, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6150

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 84, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6151

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 84, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6152

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 84, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6153

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 84, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6154

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 85, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6155

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 85, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6156

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 85, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6157

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 85, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6158

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 86, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6159

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 86, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6160

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 86, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6161

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 86, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6162

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 87, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6163

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 87, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6164

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 87, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6165

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 87, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6166

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 88, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6167

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 88, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6168

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 88, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6169

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13338}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 88, "site", "parts", 3]`.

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

## Record 6510

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 186, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6511

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 186, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6512

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 186, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6513

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 186, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6514

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 186, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6515

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 187, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6516

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 187, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6517

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 187, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6518

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 187, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6519

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 187, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6520

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 188, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6521

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 188, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6522

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 188, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6523

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 188, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6524

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 188, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6525

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 189, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6526

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 189, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6527

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 189, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6528

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 189, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6529

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 189, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6530

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 190, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6531

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 190, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6532

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 190, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6533

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 190, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6534

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 190, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6535

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 191, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6536

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 191, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6537

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 191, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6538

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 191, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6539

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 191, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6540

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 192, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6541

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 192, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6542

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 192, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6543

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 192, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6544

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 193, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6545

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 193, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6546

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 193, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6547

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 193, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6548

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 194, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6549

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 194, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6550

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 194, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6551

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 194, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6552

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 195, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6553

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 195, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6554

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 195, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6555

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 195, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6556

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 196, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6557

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 196, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6558

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 196, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6559

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 196, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6560

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 197, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6561

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 197, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6562

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 197, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6563

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 197, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6564

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 198, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6565

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 198, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6566

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 198, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6567

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 198, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6568

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 199, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6569

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 199, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6570

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 199, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6571

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 200, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6572

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 200, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6573

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 200, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6574

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 201, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6575

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 201, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6576

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 201, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6577

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 202, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6578

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 202, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6579

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 202, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6580

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 203, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6581

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 203, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6582

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 203, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6583

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 204, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6584

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 204, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6585

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 204, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6586

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 205, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6587

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 205, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6588

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 205, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6589

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 206, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6590

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 206, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6591

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 206, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6592

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 207, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6593

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 207, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6594

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 207, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6595

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 208, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6596

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 208, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6597

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 208, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6598

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 209, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6599

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 209, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6600

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 209, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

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

## Record 6993

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x2b56", "entry_rva": "0x2b56"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 0]`.


## Record 6994

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x8494", "entry_rva": "0x8494"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 1]`.


## Record 6995

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x84fc", "entry_rva": "0x84fc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 2]`.


## Record 6996

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x1350c", "entry_rva": "0x1350c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 3]`.


## Record 6997

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x24123", "entry_rva": "0x24123"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 4]`.


## Record 6998

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x241f6", "entry_rva": "0x241f6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 5]`.


## Record 6999

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x242a3", "entry_rva": "0x242a3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 6]`.


## Record 7000

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x24305", "entry_rva": "0x24305"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 7]`.


## Record 7001

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x2438b", "entry_rva": "0x2438b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 8]`.


## Record 7002

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x243d4", "entry_rva": "0x243d4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 9]`.


## Record 7003

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x244ae", "entry_rva": "0x244ae"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 10]`.


## Record 7004

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x24516", "entry_rva": "0x24516"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 11]`.


## Record 7005

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x246cd", "entry_rva": "0x246cd"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 12]`.


## Record 7006

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"instruction_rva": "0x247de", "entry_rva": "0x247db"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[0, "patches", 13]`.


## Record 7007

Historical installation and compatibility — SHLWAPI.DLL. Addresses: `{"instruction_rva": "0x100ce", "entry_rva": "0x100ce"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[1, "patches", 0]`.


## Record 7008

Historical installation and compatibility — MSADO15.DLL. Addresses: `{"instruction_rva": "0x20d9", "entry_rva": "0x20d9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[2, "patches", 0]`.


## Record 7009

Historical installation and compatibility — MSADCE.DLL. Addresses: `{"instruction_rva": "0x39ab", "entry_rva": "0x39ab"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[3, "patches", 0]`.


## Record 7010

Historical installation and compatibility — MSDATL2.DLL. Addresses: `{"instruction_rva": "0x11c2", "entry_rva": "0x11c2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[4, "patches", 0]`.


## Record 7011

Historical installation and compatibility — MSDATL2.DLL. Addresses: `{"instruction_rva": "0x5cb9", "entry_rva": "0x5cb9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[4, "patches", 1]`.


## Record 7012

Historical installation and compatibility — OLEDB32.DLL. Addresses: `{"instruction_rva": "0x1489", "entry_rva": "0x1489"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[5, "patches", 0]`.


## Record 7013

Historical installation and compatibility — OLEDB32.DLL. Addresses: `{"instruction_rva": "0x40202", "entry_rva": "0x40202"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[5, "patches", 1]`.


## Record 7014

Historical installation and compatibility — SQLOLEDB.DLL. Addresses: `{"instruction_rva": "0x1e5f", "entry_rva": "0x1e5f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-data-runtime-patches.json`; JSON path `[6, "patches", 0]`.


## Record 7015

Historical installation and compatibility — MSJAVA-386.DLL. Addresses: `{"rva": "0x1448"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-MSJAVA-patch.json`; JSON path `[]`.

replacement: `8b4c24048b5424088bc287013bc0c2080090`

## Record 7016

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a2"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0]`.

instruction: `cmpxchg dword ptr [ecx], edx`
bytes: `0fb111`

## Record 7017

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe29e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 0]`.

instruction: `int3 `
bytes: `cc`

## Record 7018

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe29f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 1]`.

instruction: `int3 `
bytes: `cc`

## Record 7019

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 2]`.

instruction: `mov eax, dword ptr [ecx]`
bytes: `8b01`

## Record 7020

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 3]`.

instruction: `cmpxchg dword ptr [ecx], edx`
bytes: `0fb111`

## Record 7021

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 4]`.

instruction: `jne 0xe2a2`
bytes: `75fb`

## Record 7022

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a7"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 5]`.

instruction: `ret `
bytes: `c3`

## Record 7023

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2a8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 0, "context", 6]`.

instruction: `sub eax, eax`
bytes: `2bc0`

## Record 7024

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2c9"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1]`.

instruction: `cmpxchg dword ptr [ecx], edx`
bytes: `0fb111`

## Record 7025

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2c2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 0]`.

instruction: `xchg dword ptr [ecx], eax`
bytes: `8701`

## Record 7026

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2c4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 1]`.

instruction: `ret `
bytes: `c3`

## Record 7027

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2c5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 2]`.

instruction: `mov eax, dword ptr [esp + 4]`
bytes: `8b442404`

## Record 7028

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2c9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 3]`.

instruction: `cmpxchg dword ptr [ecx], edx`
bytes: `0fb111`

## Record 7029

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2cc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 4]`.

instruction: `ret 4`
bytes: `c20400`

## Record 7030

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2cf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 5]`.

instruction: `pushfd `
bytes: `9c`

## Record 7031

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe2d0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 1, "context", 6]`.

instruction: `cli `
bytes: `fa`

## Record 7032

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe308"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2]`.

instruction: `lock xadd dword ptr [ecx], eax`
bytes: `f00fc101`

## Record 7033

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe304"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 0]`.

instruction: `popfd `
bytes: `9d`

## Record 7034

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe305"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 1]`.

instruction: `ret `
bytes: `c3`

## Record 7035

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe306"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 2]`.

instruction: `mov eax, edx`
bytes: `8bc2`

## Record 7036

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe308"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 3]`.

instruction: `lock xadd dword ptr [ecx], eax`
bytes: `f00fc101`

## Record 7037

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe30c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 4]`.

instruction: `ret `
bytes: `c3`

## Record 7038

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe30d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 5]`.

instruction: `add dword ptr [ecx], edx`
bytes: `0111`

## Record 7039

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe30f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 2, "context", 6]`.

instruction: `adc dword ptr [ecx + 4], 0`
bytes: `83510400`

## Record 7040

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe388"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7041

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe37e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 0]`.

instruction: `mov dword ptr [ebx], eax`
bytes: `8903`

## Record 7042

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe380"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 1]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 7043

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe382"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 2]`.

instruction: `add ecx, 0x10001`
bytes: `81c101000100`

## Record 7044

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe388"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 3]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7045

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe38c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 4]`.

instruction: `jne 0xe37e`
bytes: `75f0`

## Record 7046

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe38e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 5]`.

instruction: `pop ebp`
bytes: `5d`

## Record 7047

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe38f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 3, "context", 6]`.

instruction: `pop ebx`
bytes: `5b`

## Record 7048

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3ab"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7049

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3a1"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 7050

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3a3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 1]`.

instruction: `add ecx, 0xffff`
bytes: `81c1ffff0000`

## Record 7051

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3a9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 2]`.

instruction: `mov ebx, dword ptr [eax]`
bytes: `8b18`

## Record 7052

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3ab"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 3]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7053

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3af"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 4]`.

instruction: `jne 0xe39d`
bytes: `75ec`

## Record 7054

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3b1"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 5]`.

instruction: `pop ebp`
bytes: `5d`

## Record 7055

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3b2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 4, "context", 6]`.

instruction: `pop ebx`
bytes: `5b`

## Record 7056

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3cc"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7057

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3c0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 0]`.

instruction: `je 0xe3d2`
bytes: `7410`

## Record 7058

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3c2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 1]`.

instruction: `mov ecx, 0`
bytes: `b900000000`

## Record 7059

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3c7"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 2]`.

instruction: `mov ebx, 0`
bytes: `bb00000000`

## Record 7060

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3cc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 3]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7061

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3d0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 4]`.

instruction: `jne 0xe3be`
bytes: `75ec`

## Record 7062

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3d2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 5]`.

instruction: `pop ebp`
bytes: `5d`

## Record 7063

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe3d3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 5, "context", 6]`.

instruction: `pop ebx`
bytes: `5b`

## Record 7064

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe41e"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7065

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe415"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 0]`.

instruction: `mov edx, dword ptr [esp + 0xc]`
bytes: `8b54240c`

## Record 7066

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe419"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 1]`.

instruction: `mov eax, dword ptr [edx]`
bytes: `8b02`

## Record 7067

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe41b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 2]`.

instruction: `mov edx, dword ptr [edx + 4]`
bytes: `8b5204`

## Record 7068

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe41e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 3]`.

instruction: `cmpxchg8b qword ptr [ebp]`
bytes: `0fc74d00`

## Record 7069

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe422"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 4]`.

instruction: `pop ebp`
bytes: `5d`

## Record 7070

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe423"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 5]`.

instruction: `pop ebx`
bytes: `5b`

## Record 7071

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe424"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 6, "context", 6]`.

instruction: `ret 8`
bytes: `c20800`

## Record 7072

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b3"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7]`.

instruction: `bswap eax`
bytes: `0fc8`

## Record 7073

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7ae"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 0]`.

instruction: `mov al, ch`
bytes: `8ac5`

## Record 7074

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 1]`.

instruction: `ret `
bytes: `c3`

## Record 7075

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b1"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 2]`.

instruction: `mov eax, ecx`
bytes: `8bc1`

## Record 7076

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 3]`.

instruction: `bswap eax`
bytes: `0fc8`

## Record 7077

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 4]`.

instruction: `ret `
bytes: `c3`

## Record 7078

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 5]`.

instruction: `mov edx, eax`
bytes: `8bd0`

## Record 7079

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 7, "context", 6]`.

instruction: `mov eax, ecx`
bytes: `8bc1`

## Record 7080

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7ba"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8]`.

instruction: `bswap edx`
bytes: `0fca`

## Record 7081

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 0]`.

instruction: `ret `
bytes: `c3`

## Record 7082

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 1]`.

instruction: `mov edx, eax`
bytes: `8bd0`

## Record 7083

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 2]`.

instruction: `mov eax, ecx`
bytes: `8bc1`

## Record 7084

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7ba"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 3]`.

instruction: `bswap edx`
bytes: `0fca`

## Record 7085

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7bc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 4]`.

instruction: `bswap eax`
bytes: `0fc8`

## Record 7086

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7be"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 5]`.

instruction: `ret `
bytes: `c3`

## Record 7087

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7bf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 8, "context", 6]`.

instruction: `push ebx`
bytes: `53`

## Record 7088

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7bc"}`. Segment: None; object: object1.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9]`.

instruction: `bswap eax`
bytes: `0fc8`

## Record 7089

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 0]`.

instruction: `mov edx, eax`
bytes: `8bd0`

## Record 7090

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7b8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 1]`.

instruction: `mov eax, ecx`
bytes: `8bc1`

## Record 7091

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7ba"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 2]`.

instruction: `bswap edx`
bytes: `0fca`

## Record 7092

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7bc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 3]`.

instruction: `bswap eax`
bytes: `0fc8`

## Record 7093

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7be"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 4]`.

instruction: `ret `
bytes: `c3`

## Record 7094

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7bf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 5]`.

instruction: `push ebx`
bytes: `53`

## Record 7095

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0xe7c0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 9, "context", 6]`.

instruction: `mov ebx, 0`
bytes: `bb00000000`

## Record 7096

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1326"}`. Segment: None; object: object8.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10]`.

instruction: `cpuid `
bytes: `0fa2`

## Record 7097

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1320"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 0]`.

instruction: `wrmsr `
bytes: `0f30`

## Record 7098

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1322"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 1]`.

instruction: `ret 0xc`
bytes: `c20c00`

## Record 7099

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1325"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 2]`.

instruction: `push ebx`
bytes: `53`

## Record 7100

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1326"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 3]`.

instruction: `cpuid `
bytes: `0fa2`

## Record 7101

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1328"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 4]`.

instruction: `cmp eax, 3`
bytes: `83f803`

## Record 7102

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x132b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 5]`.

instruction: `jg 0x134d`
bytes: `7f20`

## Record 7103

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x132d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 10, "context", 6]`.

instruction: `mov eax, 1`
bytes: `b801000000`

## Record 7104

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1332"}`. Segment: None; object: object8.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11]`.

instruction: `cpuid `
bytes: `0fa2`

## Record 7105

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1328"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 0]`.

instruction: `cmp eax, 3`
bytes: `83f803`

## Record 7106

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x132b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 1]`.

instruction: `jg 0x134d`
bytes: `7f20`

## Record 7107

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x132d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 2]`.

instruction: `mov eax, 1`
bytes: `b801000000`

## Record 7108

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1332"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 3]`.

instruction: `cpuid `
bytes: `0fa2`

## Record 7109

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1334"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 4]`.

instruction: `mov ebx, eax`
bytes: `8bd8`

## Record 7110

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x1336"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 5]`.

instruction: `and eax, 0xf0`
bytes: `25f0000000`

## Record 7111

Historical installation and compatibility — ntkern.vxd. Addresses: `{"address": "0x133b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-native-source-audit.json`; JSON path `[4, "sites", 11, "context", 6]`.

instruction: `shl eax, 4`
bytes: `c1e004`

## Record 7112

Historical installation and compatibility — W98SETUP.BIN. Addresses: `{"file_offset": "0x2e6a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/SE-patch-build.json`; JSON path `["changes", 0]`.

instruction: `test byte ptr [0x57e6],6 -> test byte ptr [0x57e6],2`

## Record 7113

Historical installation and compatibility — SYSDM.CPL. Addresses: `{"file_offset": "0x21f3"}`. Segment: 1; object: None.
Evidence: `history/386-windows-patch-documentation/SE-patch-build.json`; JSON path `["changes", 1]`.

instruction: `JE rel16`

## Record 7114

Historical installation and compatibility — SYSDM.CPL. Addresses: `{"file_offset": "0x25be"}`. Segment: 1; object: None.
Evidence: `history/386-windows-patch-documentation/SE-patch-build.json`; JSON path `["changes", 2]`.

instruction: `JE rel16`
