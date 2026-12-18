# Windows Me instruction and offset history

Each numbered entry is linked to an exact source manifest and JSON position. Records span different revisions and may overlap. They are not additive counts of original instructions. The complete bytes, original/new helper bodies, checks and hashes are in instructions-offsets.json.

## Record 3

CPUID selector v1 superseded — W9XSETUP.BIN. Addresses: `{"entry_rva": 9055, "guard_rva": 33920, "native_rva": 34080, "fallback_rva": 34112, "resume_rva": 9060}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[2, "sites", 0]`.

guard_hex: `9cf606c65c0274049de994009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb456661669deb5f`
native_hex: `f606c65c06e93c9e`

## Record 8

CPUID selector v1 superseded — SYSDM.CPL. Addresses: `{"entry_rva": 3961, "guard_rva": 45008, "native_rva": 45168, "fallback_rva": 45200, "resume_rva": 3965}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch/NE-build.json`; JSON path `[5, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074266631c00fa26685c0741c66b8010000000fa26625000f0000663d0005000072066661669deb526661669deb6c`
native_hex: `0f84f65fe9065f`

## Record 34

CPUID selector v1 superseded — KERNEL32.DLL. Addresses: `{"entry_rva": 17183, "guard_rva": 536576, "native_rva": 536704, "fallback_rva": 17190, "resume_rva": 17190}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[9, "sites", 0]`.

original_span: `0fc10140c20400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9e612f8ff`
native_hex: `0fc10140c20400e99a12f8ff`

## Record 35

CPUID selector v1 superseded — KERNEL32.DLL. Addresses: `{"entry_rva": 17222, "guard_rva": 536720, "native_rva": 536848, "fallback_rva": 17229, "resume_rva": 17229}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[9, "sites", 1]`.

original_span: `0fc10148c20400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de97d12f8ff`
native_hex: `0fc10148c20400e93112f8ff`

## Record 36

CPUID selector v1 superseded — KERNEL32.DLL. Addresses: `{"entry_rva": 17283, "guard_rva": 536864, "native_rva": 536992, "fallback_rva": 17289, "resume_rva": 17289}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[9, "sites", 2]`.

original_span: `0fb111c20c00`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de92912f8ff`
native_hex: `0fb111c20c00e9de11f8ff`

## Record 37

CPUID selector v1 superseded — KERNEL32.DLL. Addresses: `{"entry_rva": 17328, "guard_rva": 537008, "native_rva": 537136, "fallback_rva": 17334, "resume_rva": 17334}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[9, "sites", 3]`.

original_span: `0fc101c20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9c611f8ff`
native_hex: `0fc101c20800e97b11f8ff`

## Record 38

CPUID selector v1 superseded — SHLWAPI.DLL. Addresses: `{"entry_rva": 94885, "guard_rva": 313616, "native_rva": 313744, "fallback_rva": 287576, "resume_rva": 94891}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[10, "sites", 0]`.

original_span: `558bec8b4d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9089affff`
native_hex: `558bec8b4d08e910a9fcff`

## Record 39

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 77859, "guard_rva": 225632, "native_rva": 225760, "fallback_rva": 224928, "resume_rva": 77864}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 0]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de900fdffff`
native_hex: `0fc88b5210e93ebefdff`

## Record 40

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 79701, "guard_rva": 225776, "native_rva": 225904, "fallback_rva": 224945, "resume_rva": 79706}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 1]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de981fcffff`
native_hex: `0fc88b5210e9e0c4fdff`

## Record 41

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 80364, "guard_rva": 225920, "native_rva": 226048, "fallback_rva": 224962, "resume_rva": 80371}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 2]`.

original_span: `0fc88bd88b4508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de902fcffff`
native_hex: `0fc88bd88b4508e9e7c6fdff`

## Record 42

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 80371, "guard_rva": 226064, "native_rva": 226192, "fallback_rva": 224981, "resume_rva": 80378}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 3]`.

original_span: `0fc83bc7897d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de985fbffff`
native_hex: `0fc83bc7897d08e95ec6fdff`

## Record 43

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 80694, "guard_rva": 226208, "native_rva": 226336, "fallback_rva": 225000, "resume_rva": 80700}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 4]`.

original_span: `0fc88b1133ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de908fbffff`
native_hex: `0fc88b1133ffe911c7fdff`

## Record 44

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 80832, "guard_rva": 226352, "native_rva": 226480, "fallback_rva": 225018, "resume_rva": 80837}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 5]`.

original_span: `0fc88945ec`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de98afaffff`
native_hex: `0fc88945ece90bc7fdff`

## Record 45

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81221, "guard_rva": 226496, "native_rva": 226624, "fallback_rva": 225035, "resume_rva": 81226}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 6]`.

original_span: `0fc88d55fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de90bfaffff`
native_hex: `0fc88d55fce900c8fdff`

## Record 46

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81327, "guard_rva": 226640, "native_rva": 226768, "fallback_rva": 225052, "resume_rva": 81333}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 7]`.

original_span: `0fc88365b400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de98cf9ffff`
native_hex: `0fc88365b400e9dac7fdff`

## Record 47

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81457, "guard_rva": 226784, "native_rva": 226912, "fallback_rva": 225070, "resume_rva": 81463}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 8]`.

original_span: `0fc88365b400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de90ef9ffff`
native_hex: `0fc88365b400e9ccc7fdff`

## Record 48

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81577, "guard_rva": 226928, "native_rva": 227056, "fallback_rva": 225088, "resume_rva": 81582}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 9]`.

original_span: `0fc86a2059`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de990f8ffff`
native_hex: `0fc86a2059e9b4c7fdff`

## Record 49

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81611, "guard_rva": 227072, "native_rva": 227200, "fallback_rva": 225105, "resume_rva": 81618}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 10]`.

original_span: `0fc88bd08975fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de911f8ffff`
native_hex: `0fc88bd08975fce946c7fdff`

## Record 50

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 81624, "guard_rva": 227216, "native_rva": 227344, "fallback_rva": 225124, "resume_rva": 81629}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 11]`.

original_span: `0fc88d4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de994f7ffff`
native_hex: `0fc88d4d14e9c3c6fdff`

## Record 51

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 111553, "guard_rva": 227360, "native_rva": 227488, "fallback_rva": 225141, "resume_rva": 111558}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 12]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de915f7ffff`
native_hex: `0fc88b5210e91c3bfeff`

## Record 52

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 111997, "guard_rva": 227504, "native_rva": 227632, "fallback_rva": 225158, "resume_rva": 112002}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 13]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de996f6ffff`
native_hex: `0fc88b5210e9483cfeff`

## Record 53

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 112397, "guard_rva": 227648, "native_rva": 227776, "fallback_rva": 225175, "resume_rva": 112403}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 14]`.

original_span: `0fc88b1133ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de917f6ffff`
native_hex: `0fc88b1133ffe9483dfeff`

## Record 54

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 10649, "guard_rva": 227792, "native_rva": 227920, "fallback_rva": 225216, "resume_rva": 10656}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 15]`.

original_span: `f00fc10183f801`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9b0f5ffff`
native_hex: `f00fc10183f801e944affcff`

## Record 55

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 63232, "guard_rva": 227936, "native_rva": 228064, "fallback_rva": 225260, "resume_rva": 63238}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 16]`.

original_span: `f00fc10133c9`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de94cf5ffff`
native_hex: `f00fc10133c9e91b7cfdff`

## Record 56

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 63367, "guard_rva": 228080, "native_rva": 228208, "fallback_rva": 225303, "resume_rva": 63376}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 17]`.

original_span: `f00fc101b8f72b0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9e7f4ffff`
native_hex: `f00fc101b8f72b0000e9127cfdff`

## Record 57

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 64300, "guard_rva": 228224, "native_rva": 228352, "fallback_rva": 225349, "resume_rva": 64307}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 18]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de985f4ffff`
native_hex: `f00fc1018b4df4e9277ffdff`

## Record 58

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 64625, "guard_rva": 228368, "native_rva": 228496, "fallback_rva": 225393, "resume_rva": 64632}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 19]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de921f4ffff`
native_hex: `f00fc1018b4df4e9dc7ffdff`

## Record 59

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 65728, "guard_rva": 228512, "native_rva": 228640, "fallback_rva": 225437, "resume_rva": 65735}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 20]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9bdf3ffff`
native_hex: `f00fc1018b4df4e99b83fdff`

## Record 60

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 66787, "guard_rva": 228656, "native_rva": 228784, "fallback_rva": 225481, "resume_rva": 66794}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 21]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de959f3ffff`
native_hex: `f00fc1018b4df4e92e87fdff`

## Record 61

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 114759, "guard_rva": 228800, "native_rva": 228928, "fallback_rva": 225525, "resume_rva": 114766}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 22]`.

original_span: `f00fc101894728`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9f5f2ffff`
native_hex: `f00fc101894728e90242feff`

## Record 62

CPUID selector v1 superseded — TCPIP.SYS. Addresses: `{"entry_rva": 173664, "guard_rva": 228944, "native_rva": 229072, "fallback_rva": 225569, "resume_rva": 173673}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[11, "sites", 23]`.

original_span: `f00fc101681cf30300`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de991f2ffff`
native_hex: `f00fc101681cf30300e98b27ffff`

## Record 63

CPUID selector v1 superseded — MSXML.DLL. Addresses: `{"entry_rva": 54774, "guard_rva": 544768, "native_rva": 544896, "fallback_rva": 394642, "resume_rva": 54782}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[12, "sites", 0]`.

original_span: `8b4c24048b542408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de952b5fdff`
native_hex: `8b4c24048b542408e97185f8ff`

## Record 64

CPUID selector v1 superseded — MSXML.DLL. Addresses: `{"entry_rva": 54792, "guard_rva": 544912, "native_rva": 545040, "fallback_rva": 394816, "resume_rva": 54800}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[12, "sites", 1]`.

original_span: `8b4c24048b442408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de970b5fdff`
native_hex: `8b4c24048b442408e9f384f8ff`

## Record 65

CPUID selector v1 superseded — MSDART32.DLL. Addresses: `{"entry_rva": 6307, "guard_rva": 24848, "native_rva": 24976, "fallback_rva": 10160, "resume_rva": 6313}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[13, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de960c6ffff`
native_hex: `f00fb10e85c0e90eb7ffff`

## Record 66

CPUID selector v1 superseded — MSDART32.DLL. Addresses: `{"entry_rva": 7922, "guard_rva": 24992, "native_rva": 25120, "fallback_rva": 10336, "resume_rva": 7928}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[13, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de980c6ffff`
native_hex: `f00fb10e3bc2e9cdbcffff`

## Record 67

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 8750, "guard_rva": 213264, "native_rva": 213392, "fallback_rva": 196142, "resume_rva": 8756}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 0]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9debcffff`
native_hex: `f00fb1113bf0e999e0fcff`

## Record 68

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 8854, "guard_rva": 213408, "native_rva": 213536, "fallback_rva": 196154, "resume_rva": 8860}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 1]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de95abcffff`
native_hex: `f00fb1113bc7e971e0fcff`

## Record 69

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 14429, "guard_rva": 213552, "native_rva": 213680, "fallback_rva": 196166, "resume_rva": 14434}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 2]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9d6bbffff`
native_hex: `f00fb10e5ee9a8f5fcff`

## Record 70

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 110118, "guard_rva": 213696, "native_rva": 213824, "fallback_rva": 196185, "resume_rva": 110124}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 3]`.

original_span: `f00fb1113bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de959bbffff`
native_hex: `f00fb1113bc3e9e16afeff`

## Record 71

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 184502, "guard_rva": 213840, "native_rva": 213968, "fallback_rva": 196197, "resume_rva": 184508}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 4]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9d5baffff`
native_hex: `f00fb11185c0e9e18cffff`

## Record 72

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185122, "guard_rva": 213984, "native_rva": 214112, "fallback_rva": 196209, "resume_rva": 185129}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 5]`.

original_span: `8b55f8f00fb111`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de951baffff`
native_hex: `8b55f8f00fb111e9bd8effff`

## Record 73

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185294, "guard_rva": 214128, "native_rva": 214256, "fallback_rva": 196222, "resume_rva": 185300}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 6]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9ceb9ffff`
native_hex: `f00fb1113bf0e9d98effff`

## Record 74

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185496, "guard_rva": 214272, "native_rva": 214400, "fallback_rva": 196234, "resume_rva": 185502}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 7]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de94ab9ffff`
native_hex: `f00fb1113bf8e9138fffff`

## Record 75

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185660, "guard_rva": 214416, "native_rva": 214544, "fallback_rva": 196246, "resume_rva": 185666}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 8]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9c6b8ffff`
native_hex: `f00fb1113bf8e9278fffff`

## Record 76

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185752, "guard_rva": 214560, "native_rva": 214688, "fallback_rva": 196258, "resume_rva": 185758}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 9]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de942b8ffff`
native_hex: `f00fb1113bf8e9f38effff`

## Record 77

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185883, "guard_rva": 214704, "native_rva": 214832, "fallback_rva": 196270, "resume_rva": 185890}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 10]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9beb7ffff`
native_hex: `f00fb1113945fce9e68effff`

## Record 78

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 185953, "guard_rva": 214848, "native_rva": 214976, "fallback_rva": 196283, "resume_rva": 185960}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 11]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de93bb7ffff`
native_hex: `f00fb1113945fce99c8effff`

## Record 79

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 186165, "guard_rva": 214992, "native_rva": 215120, "fallback_rva": 196296, "resume_rva": 186171}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 12]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9b8b6ffff`
native_hex: `f00fb11185c0e9e08effff`

## Record 80

CPUID selector v1 superseded — ODBC32.DLL. Addresses: `{"entry_rva": 186266, "guard_rva": 215136, "native_rva": 215264, "fallback_rva": 196308, "resume_rva": 186272}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[14, "sites", 13]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de934b6ffff`
native_hex: `f00fb1113bc7e9b58effff`

## Record 81

CPUID selector v1 superseded — SQLOLEDB.DLL. Addresses: `{"entry_rva": 7454, "guard_rva": 540944, "native_rva": 541072, "fallback_rva": 411034, "resume_rva": 7461}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[15, "sites", 0]`.

original_span: `558bec568b7508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de94a04feff`
native_hex: `558bec568b7508e989dbf7ff`

## Record 82

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 23899, "guard_rva": 43280, "native_rva": 43408, "fallback_rva": 42572, "resume_rva": 23905}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 0]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9fcfcffff`
native_hex: `f00fb1113bf0e9c6b3ffff`

## Record 83

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 23998, "guard_rva": 43424, "native_rva": 43552, "fallback_rva": 42584, "resume_rva": 24004}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 1]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de978fcffff`
native_hex: `f00fb1113bf0e999b3ffff`

## Record 84

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24093, "guard_rva": 43568, "native_rva": 43696, "fallback_rva": 42596, "resume_rva": 24099}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 2]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9f4fbffff`
native_hex: `f00fb11185c0e968b3ffff`

## Record 85

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24161, "guard_rva": 43712, "native_rva": 43840, "fallback_rva": 42608, "resume_rva": 24167}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 3]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de970fbffff`
native_hex: `f00fb1113bf0e91cb3ffff`

## Record 86

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24250, "guard_rva": 43856, "native_rva": 43984, "fallback_rva": 42620, "resume_rva": 24256}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 4]`.

original_span: `f00fb1113bc6`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9ecfaffff`
native_hex: `f00fb1113bc6e9e5b2ffff`

## Record 87

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24290, "guard_rva": 44000, "native_rva": 44128, "fallback_rva": 42632, "resume_rva": 24296}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 5]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de968faffff`
native_hex: `f00fb1113bf0e97db2ffff`

## Record 88

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24321, "guard_rva": 44144, "native_rva": 44272, "fallback_rva": 42644, "resume_rva": 24327}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 6]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9e4f9ffff`
native_hex: `f00fb1113bf0e90cb2ffff`

## Record 89

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24399, "guard_rva": 44288, "native_rva": 44416, "fallback_rva": 42656, "resume_rva": 24405}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 7]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de960f9ffff`
native_hex: `f00fb1113bc7e9cab1ffff`

## Record 90

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24464, "guard_rva": 44432, "native_rva": 44560, "fallback_rva": 42668, "resume_rva": 24470}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 8]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9dcf8ffff`
native_hex: `f00fb1113bf8e97bb1ffff`

## Record 91

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24495, "guard_rva": 44576, "native_rva": 44704, "fallback_rva": 42680, "resume_rva": 24501}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 9]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de958f8ffff`
native_hex: `f00fb1113bf8e90ab1ffff`

## Record 92

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24614, "guard_rva": 44720, "native_rva": 44848, "fallback_rva": 42692, "resume_rva": 24620}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 10]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9d4f7ffff`
native_hex: `f00fb11185c0e9f1b0ffff`

## Record 93

CPUID selector v1 superseded — MTXDM.DLL. Addresses: `{"entry_rva": 24691, "guard_rva": 44864, "native_rva": 44992, "fallback_rva": 42704, "resume_rva": 24697}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[16, "sites", 11]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de950f7ffff`
native_hex: `f00fb11185c0e9aeb0ffff`

## Record 94

CPUID selector v1 superseded — MSJAVA.DLL. Addresses: `{"entry_rva": 6240, "guard_rva": 954368, "native_rva": 954496, "fallback_rva": 954523, "resume_rva": 6258}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[17, "sites", 0]`.

original_span: `8b4c24048b5424088b010fb11175fbc20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619deb5e`
native_hex: `8b4c24048b5424088b010fb1110f85f7ffffffc20800e9d787f1ff`

## Record 95

CPUID selector v1 superseded — MSOERT2.DLL. Addresses: `{"entry_rva": 20463, "guard_rva": 90112, "native_rva": 90240, "fallback_rva": 57504, "resume_rva": 20489}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/PE-build.json`; JSON path `[18, "sites", 0]`.

original_span: `a180f4a2783bc70f85ec640000a184f4a2783bc70f85ed640000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de96080ffff`
native_hex: `a180f4a2783bc70f855b54ffffa184f4a2783bc70f855c54ffffe96aeffeff`

## Record 96

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 7536, "guard_rva": 24176, "native_rva": 24304, "fallback_rva": 24112, "resume_rva": 7544}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 0]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619deb83`
native_hex: `8b4c24048b542408e97bbeffff`

## Record 97

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 60956, "guard_rva": 63456, "native_rva": 63584, "fallback_rva": 63004, "resume_rva": 60962}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 1]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9fcfdffff`
native_hex: `8b01f00fb111e9b7f5ffff`

## Record 98

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 60965, "guard_rva": 63600, "native_rva": 63728, "fallback_rva": 63041, "resume_rva": 60970}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 2]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de991fdffff`
native_hex: `b8ffffffffe930f5ffff`

## Record 99

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 60976, "guard_rva": 63744, "native_rva": 63872, "fallback_rva": 63082, "resume_rva": 60981}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 3]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de92afdffff`
native_hex: `b801000000e9abf4ffff`

## Record 100

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 60992, "guard_rva": 63888, "native_rva": 64016, "fallback_rva": 63119, "resume_rva": 60999}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 4]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9bffcffff`
native_hex: `8b4424040fb111e92bf4ffff`

## Record 101

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 61057, "guard_rva": 64032, "native_rva": 64160, "fallback_rva": 63166, "resume_rva": 61063}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 5]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de95efcffff`
native_hex: `8bc2f00fc101e9dcf3ffff`

## Record 102

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 48007, "guard_rva": 64176, "native_rva": 64304, "fallback_rva": 63201, "resume_rva": 48016}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 6]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9f1fbffff`
native_hex: `f00fb10ab800000000e952c0ffff`

## Record 103

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 48056, "guard_rva": 64320, "native_rva": 64448, "fallback_rva": 63251, "resume_rva": 48065}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 7]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de993fbffff`
native_hex: `f00fb10ab800000000e9f3bfffff`

## Record 104

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 48126, "guard_rva": 64464, "native_rva": 64592, "fallback_rva": 63301, "resume_rva": 48135}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 8]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de935fbffff`
native_hex: `f00fb10ab800000000e9a9bfffff`

## Record 105

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 48174, "guard_rva": 64608, "native_rva": 64736, "fallback_rva": 63351, "resume_rva": 48183}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 9]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de9d7faffff`
native_hex: `f00fb10ab800000000e949bfffff`

## Record 106

CPUID selector v1 superseded — VMM32.VXD. Addresses: `{"entry_rva": 48507, "guard_rva": 64752, "native_rva": 64880, "fallback_rva": 63401, "resume_rva": 48516}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch/VMM-build.json`; JSON path `[0, "sites", 10]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741f31c00fa285c07417b8010000000fa225000f00003d000500007204619deb47619de979faffff`
native_hex: `f00fb10ab800000000e906c0ffff`

## Record 109

CPUID selector v2 — W9XSETUP.BIN. Addresses: `{"entry_rva": 9055, "guard_rva": 33920, "native_rva": 34144, "fallback_rva": 34176, "resume_rva": 9060}`. Segment: 2; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[2, "sites", 0]`.

guard_hex: `9cf606c65c0274049de9d4009d669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb556661669deb6f`
native_hex: `f606c65c06e9fc9d`

## Record 114

CPUID selector v2 — SYSDM.CPL. Addresses: `{"entry_rva": 3961, "guard_rva": 45008, "native_rva": 45232, "fallback_rva": 45264, "resume_rva": 3965}`. Segment: 1; object: None.
Evidence: `history/386-cpuid-dispatch-v2/NE-build.json`; JSON path `[5, "sites", 0]`.

guard_hex: `669c6660669c66586689c16635000020006650669d669c66586651669d6631c866a90000200074226631c00fa26685c0741866b8010000000fa26625000f0000663d000400007236eb2e6689e26683e4fc669c66586689c16635000004006650669d669c66586651669d6689d46631c866a90000040074066661669deb626661669deb7c`
native_hex: `0f84b65fe9c65e`

## Record 140

CPUID selector v2 — KERNEL32.DLL. Addresses: `{"entry_rva": 17183, "guard_rva": 536576, "native_rva": 536704, "fallback_rva": 17190, "resume_rva": 17190}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[9, "sites", 0]`.

original_span: `0fc10140c20400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9c512f8ff`
native_hex: `0fc10140c20400e99a12f8ff`

## Record 141

CPUID selector v2 — KERNEL32.DLL. Addresses: `{"entry_rva": 17222, "guard_rva": 536720, "native_rva": 536848, "fallback_rva": 17229, "resume_rva": 17229}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[9, "sites", 1]`.

original_span: `0fc10148c20400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95c12f8ff`
native_hex: `0fc10148c20400e93112f8ff`

## Record 142

CPUID selector v2 — KERNEL32.DLL. Addresses: `{"entry_rva": 17283, "guard_rva": 536864, "native_rva": 536992, "fallback_rva": 17289, "resume_rva": 17289}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[9, "sites", 2]`.

original_span: `0fb111c20c00`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90812f8ff`
native_hex: `0fb111c20c00e9de11f8ff`

## Record 143

CPUID selector v2 — KERNEL32.DLL. Addresses: `{"entry_rva": 17328, "guard_rva": 537008, "native_rva": 537136, "fallback_rva": 17334, "resume_rva": 17334}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[9, "sites", 3]`.

original_span: `0fc101c20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9a511f8ff`
native_hex: `0fc101c20800e97b11f8ff`

## Record 144

CPUID selector v2 — SHLWAPI.DLL. Addresses: `{"entry_rva": 94885, "guard_rva": 313616, "native_rva": 313744, "fallback_rva": 287576, "resume_rva": 94891}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[10, "sites", 0]`.

original_span: `558bec8b4d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9e799ffff`
native_hex: `558bec8b4d08e910a9fcff`

## Record 145

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 77859, "guard_rva": 225632, "native_rva": 225760, "fallback_rva": 224928, "resume_rva": 77864}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 0]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dffcffff`
native_hex: `0fc88b5210e93ebefdff`

## Record 146

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 79701, "guard_rva": 225776, "native_rva": 225904, "fallback_rva": 224945, "resume_rva": 79706}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 1]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de960fcffff`
native_hex: `0fc88b5210e9e0c4fdff`

## Record 147

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 80364, "guard_rva": 225920, "native_rva": 226048, "fallback_rva": 224962, "resume_rva": 80371}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 2]`.

original_span: `0fc88bd88b4508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9e1fbffff`
native_hex: `0fc88bd88b4508e9e7c6fdff`

## Record 148

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 80371, "guard_rva": 226064, "native_rva": 226192, "fallback_rva": 224981, "resume_rva": 80378}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 3]`.

original_span: `0fc83bc7897d08`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de964fbffff`
native_hex: `0fc83bc7897d08e95ec6fdff`

## Record 149

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 80694, "guard_rva": 226208, "native_rva": 226336, "fallback_rva": 225000, "resume_rva": 80700}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 4]`.

original_span: `0fc88b1133ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9e7faffff`
native_hex: `0fc88b1133ffe911c7fdff`

## Record 150

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 80832, "guard_rva": 226352, "native_rva": 226480, "fallback_rva": 225018, "resume_rva": 80837}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 5]`.

original_span: `0fc88945ec`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de969faffff`
native_hex: `0fc88945ece90bc7fdff`

## Record 151

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81221, "guard_rva": 226496, "native_rva": 226624, "fallback_rva": 225035, "resume_rva": 81226}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 6]`.

original_span: `0fc88d55fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eaf9ffff`
native_hex: `0fc88d55fce900c8fdff`

## Record 152

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81327, "guard_rva": 226640, "native_rva": 226768, "fallback_rva": 225052, "resume_rva": 81333}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 7]`.

original_span: `0fc88365b400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96bf9ffff`
native_hex: `0fc88365b400e9dac7fdff`

## Record 153

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81457, "guard_rva": 226784, "native_rva": 226912, "fallback_rva": 225070, "resume_rva": 81463}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 8]`.

original_span: `0fc88365b400`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9edf8ffff`
native_hex: `0fc88365b400e9ccc7fdff`

## Record 154

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81577, "guard_rva": 226928, "native_rva": 227056, "fallback_rva": 225088, "resume_rva": 81582}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 9]`.

original_span: `0fc86a2059`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96ff8ffff`
native_hex: `0fc86a2059e9b4c7fdff`

## Record 155

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81611, "guard_rva": 227072, "native_rva": 227200, "fallback_rva": 225105, "resume_rva": 81618}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 10]`.

original_span: `0fc88bd08975fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9f0f7ffff`
native_hex: `0fc88bd08975fce946c7fdff`

## Record 156

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 81624, "guard_rva": 227216, "native_rva": 227344, "fallback_rva": 225124, "resume_rva": 81629}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 11]`.

original_span: `0fc88d4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de973f7ffff`
native_hex: `0fc88d4d14e9c3c6fdff`

## Record 157

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 111553, "guard_rva": 227360, "native_rva": 227488, "fallback_rva": 225141, "resume_rva": 111558}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 12]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9f4f6ffff`
native_hex: `0fc88b5210e91c3bfeff`

## Record 158

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 111997, "guard_rva": 227504, "native_rva": 227632, "fallback_rva": 225158, "resume_rva": 112002}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 13]`.

original_span: `0fc88b5210`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de975f6ffff`
native_hex: `0fc88b5210e9483cfeff`

## Record 159

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 112397, "guard_rva": 227648, "native_rva": 227776, "fallback_rva": 225175, "resume_rva": 112403}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 14]`.

original_span: `0fc88b1133ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9f6f5ffff`
native_hex: `0fc88b1133ffe9483dfeff`

## Record 160

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 10649, "guard_rva": 227792, "native_rva": 227920, "fallback_rva": 225216, "resume_rva": 10656}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 15]`.

original_span: `f00fc10183f801`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ff5ffff`
native_hex: `f00fc10183f801e944affcff`

## Record 161

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 63232, "guard_rva": 227936, "native_rva": 228064, "fallback_rva": 225260, "resume_rva": 63238}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 16]`.

original_span: `f00fc10133c9`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92bf5ffff`
native_hex: `f00fc10133c9e91b7cfdff`

## Record 162

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 63367, "guard_rva": 228080, "native_rva": 228208, "fallback_rva": 225303, "resume_rva": 63376}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 17]`.

original_span: `f00fc101b8f72b0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9c6f4ffff`
native_hex: `f00fc101b8f72b0000e9127cfdff`

## Record 163

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 64300, "guard_rva": 228224, "native_rva": 228352, "fallback_rva": 225349, "resume_rva": 64307}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 18]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de964f4ffff`
native_hex: `f00fc1018b4df4e9277ffdff`

## Record 164

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 64625, "guard_rva": 228368, "native_rva": 228496, "fallback_rva": 225393, "resume_rva": 64632}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 19]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de900f4ffff`
native_hex: `f00fc1018b4df4e9dc7ffdff`

## Record 165

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 65728, "guard_rva": 228512, "native_rva": 228640, "fallback_rva": 225437, "resume_rva": 65735}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 20]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99cf3ffff`
native_hex: `f00fc1018b4df4e99b83fdff`

## Record 166

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 66787, "guard_rva": 228656, "native_rva": 228784, "fallback_rva": 225481, "resume_rva": 66794}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 21]`.

original_span: `f00fc1018b4df4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de938f3ffff`
native_hex: `f00fc1018b4df4e92e87fdff`

## Record 167

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 114759, "guard_rva": 228800, "native_rva": 228928, "fallback_rva": 225525, "resume_rva": 114766}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 22]`.

original_span: `f00fc101894728`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9d4f2ffff`
native_hex: `f00fc101894728e90242feff`

## Record 168

CPUID selector v2 — TCPIP.SYS. Addresses: `{"entry_rva": 173664, "guard_rva": 228944, "native_rva": 229072, "fallback_rva": 225569, "resume_rva": 173673}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[11, "sites", 23]`.

original_span: `f00fc101681cf30300`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de970f2ffff`
native_hex: `f00fc101681cf30300e98b27ffff`

## Record 169

CPUID selector v2 — MSXML.DLL. Addresses: `{"entry_rva": 54774, "guard_rva": 544768, "native_rva": 544896, "fallback_rva": 394642, "resume_rva": 54782}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[12, "sites", 0]`.

original_span: `8b4c24048b542408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de931b5fdff`
native_hex: `8b4c24048b542408e97185f8ff`

## Record 170

CPUID selector v2 — MSXML.DLL. Addresses: `{"entry_rva": 54792, "guard_rva": 544912, "native_rva": 545040, "fallback_rva": 394816, "resume_rva": 54800}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[12, "sites", 1]`.

original_span: `8b4c24048b442408`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fb5fdff`
native_hex: `8b4c24048b442408e9f384f8ff`

## Record 171

CPUID selector v2 — MSDART32.DLL. Addresses: `{"entry_rva": 6307, "guard_rva": 24848, "native_rva": 24976, "fallback_rva": 10160, "resume_rva": 6313}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[13, "sites", 0]`.

original_span: `f00fb10e85c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fc6ffff`
native_hex: `f00fb10e85c0e90eb7ffff`

## Record 172

CPUID selector v2 — MSDART32.DLL. Addresses: `{"entry_rva": 7922, "guard_rva": 24992, "native_rva": 25120, "fallback_rva": 10336, "resume_rva": 7928}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[13, "sites", 1]`.

original_span: `f00fb10e3bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fc6ffff`
native_hex: `f00fb10e3bc2e9cdbcffff`

## Record 173

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 8750, "guard_rva": 213264, "native_rva": 213392, "fallback_rva": 196142, "resume_rva": 8756}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 0]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bdbcffff`
native_hex: `f00fb1113bf0e999e0fcff`

## Record 174

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 8854, "guard_rva": 213408, "native_rva": 213536, "fallback_rva": 196154, "resume_rva": 8860}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 1]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de939bcffff`
native_hex: `f00fb1113bc7e971e0fcff`

## Record 175

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 14429, "guard_rva": 213552, "native_rva": 213680, "fallback_rva": 196166, "resume_rva": 14434}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 2]`.

original_span: `f00fb10e5e`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9b5bbffff`
native_hex: `f00fb10e5ee9a8f5fcff`

## Record 176

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 110118, "guard_rva": 213696, "native_rva": 213824, "fallback_rva": 196185, "resume_rva": 110124}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 3]`.

original_span: `f00fb1113bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de938bbffff`
native_hex: `f00fb1113bc3e9e16afeff`

## Record 177

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 184502, "guard_rva": 213840, "native_rva": 213968, "fallback_rva": 196197, "resume_rva": 184508}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 4]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9b4baffff`
native_hex: `f00fb11185c0e9e18cffff`

## Record 178

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185122, "guard_rva": 213984, "native_rva": 214112, "fallback_rva": 196209, "resume_rva": 185129}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 5]`.

original_span: `8b55f8f00fb111`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de930baffff`
native_hex: `8b55f8f00fb111e9bd8effff`

## Record 179

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185294, "guard_rva": 214128, "native_rva": 214256, "fallback_rva": 196222, "resume_rva": 185300}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 6]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9adb9ffff`
native_hex: `f00fb1113bf0e9d98effff`

## Record 180

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185496, "guard_rva": 214272, "native_rva": 214400, "fallback_rva": 196234, "resume_rva": 185502}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 7]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de929b9ffff`
native_hex: `f00fb1113bf8e9138fffff`

## Record 181

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185660, "guard_rva": 214416, "native_rva": 214544, "fallback_rva": 196246, "resume_rva": 185666}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 8]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9a5b8ffff`
native_hex: `f00fb1113bf8e9278fffff`

## Record 182

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185752, "guard_rva": 214560, "native_rva": 214688, "fallback_rva": 196258, "resume_rva": 185758}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 9]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de921b8ffff`
native_hex: `f00fb1113bf8e9f38effff`

## Record 183

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185883, "guard_rva": 214704, "native_rva": 214832, "fallback_rva": 196270, "resume_rva": 185890}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 10]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99db7ffff`
native_hex: `f00fb1113945fce9e68effff`

## Record 184

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 185953, "guard_rva": 214848, "native_rva": 214976, "fallback_rva": 196283, "resume_rva": 185960}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 11]`.

original_span: `f00fb1113945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ab7ffff`
native_hex: `f00fb1113945fce99c8effff`

## Record 185

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 186165, "guard_rva": 214992, "native_rva": 215120, "fallback_rva": 196296, "resume_rva": 186171}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 12]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de997b6ffff`
native_hex: `f00fb11185c0e9e08effff`

## Record 186

CPUID selector v2 — ODBC32.DLL. Addresses: `{"entry_rva": 186266, "guard_rva": 215136, "native_rva": 215264, "fallback_rva": 196308, "resume_rva": 186272}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[14, "sites", 13]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de913b6ffff`
native_hex: `f00fb1113bc7e9b58effff`

## Record 187

CPUID selector v2 — SQLOLEDB.DLL. Addresses: `{"entry_rva": 7454, "guard_rva": 540944, "native_rva": 541072, "fallback_rva": 411034, "resume_rva": 7461}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[15, "sites", 0]`.

original_span: `558bec568b7508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92904feff`
native_hex: `558bec568b7508e989dbf7ff`

## Record 188

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 23899, "guard_rva": 43280, "native_rva": 43408, "fallback_rva": 42572, "resume_rva": 23905}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 0]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dbfcffff`
native_hex: `f00fb1113bf0e9c6b3ffff`

## Record 189

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 23998, "guard_rva": 43424, "native_rva": 43552, "fallback_rva": 42584, "resume_rva": 24004}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 1]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de957fcffff`
native_hex: `f00fb1113bf0e999b3ffff`

## Record 190

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24093, "guard_rva": 43568, "native_rva": 43696, "fallback_rva": 42596, "resume_rva": 24099}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 2]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9d3fbffff`
native_hex: `f00fb11185c0e968b3ffff`

## Record 191

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24161, "guard_rva": 43712, "native_rva": 43840, "fallback_rva": 42608, "resume_rva": 24167}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 3]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ffbffff`
native_hex: `f00fb1113bf0e91cb3ffff`

## Record 192

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24250, "guard_rva": 43856, "native_rva": 43984, "fallback_rva": 42620, "resume_rva": 24256}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 4]`.

original_span: `f00fb1113bc6`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cbfaffff`
native_hex: `f00fb1113bc6e9e5b2ffff`

## Record 193

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24290, "guard_rva": 44000, "native_rva": 44128, "fallback_rva": 42632, "resume_rva": 24296}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 5]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de947faffff`
native_hex: `f00fb1113bf0e97db2ffff`

## Record 194

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24321, "guard_rva": 44144, "native_rva": 44272, "fallback_rva": 42644, "resume_rva": 24327}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 6]`.

original_span: `f00fb1113bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9c3f9ffff`
native_hex: `f00fb1113bf0e90cb2ffff`

## Record 195

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24399, "guard_rva": 44288, "native_rva": 44416, "fallback_rva": 42656, "resume_rva": 24405}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 7]`.

original_span: `f00fb1113bc7`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff9ffff`
native_hex: `f00fb1113bc7e9cab1ffff`

## Record 196

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24464, "guard_rva": 44432, "native_rva": 44560, "fallback_rva": 42668, "resume_rva": 24470}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 8]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bbf8ffff`
native_hex: `f00fb1113bf8e97bb1ffff`

## Record 197

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24495, "guard_rva": 44576, "native_rva": 44704, "fallback_rva": 42680, "resume_rva": 24501}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 9]`.

original_span: `f00fb1113bf8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de937f8ffff`
native_hex: `f00fb1113bf8e90ab1ffff`

## Record 198

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24614, "guard_rva": 44720, "native_rva": 44848, "fallback_rva": 42692, "resume_rva": 24620}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 10]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9b3f7ffff`
native_hex: `f00fb11185c0e9f1b0ffff`

## Record 199

CPUID selector v2 — MTXDM.DLL. Addresses: `{"entry_rva": 24691, "guard_rva": 44864, "native_rva": 44992, "fallback_rva": 42704, "resume_rva": 24697}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[16, "sites", 11]`.

original_span: `f00fb11185c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff7ffff`
native_hex: `f00fb11185c0e9aeb0ffff`

## Record 200

CPUID selector v2 — MSJAVA.DLL. Addresses: `{"entry_rva": 6240, "guard_rva": 954368, "native_rva": 954496, "fallback_rva": 954523, "resume_rva": 6258}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[17, "sites", 0]`.

original_span: `8b4c24048b5424088b010fb11175fbc20800`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb3d`
native_hex: `8b4c24048b5424088b010fb1110f85f7ffffffc20800e9d787f1ff`

## Record 201

CPUID selector v2 — MSOERT2.DLL. Addresses: `{"entry_rva": 20463, "guard_rva": 90112, "native_rva": 90240, "fallback_rva": 57504, "resume_rva": 20489}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/PE-build.json`; JSON path `[18, "sites", 0]`.

original_span: `a180f4a2783bc70f85ec640000a184f4a2783bc70f85ed640000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93f80ffff`
native_hex: `a180f4a2783bc70f855b54ffffa184f4a2783bc70f855c54ffffe96aeffeff`

## Record 202

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 7536, "guard_rva": 24176, "native_rva": 24304, "fallback_rva": 24112, "resume_rva": 7544}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 0]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fffffff`
native_hex: `8b4c24048b542408e97bbeffff`

## Record 203

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 60956, "guard_rva": 63456, "native_rva": 63584, "fallback_rva": 63004, "resume_rva": 60962}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 1]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dbfdffff`
native_hex: `8b01f00fb111e9b7f5ffff`

## Record 204

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 60965, "guard_rva": 63600, "native_rva": 63728, "fallback_rva": 63041, "resume_rva": 60970}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 2]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de970fdffff`
native_hex: `b8ffffffffe930f5ffff`

## Record 205

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 60976, "guard_rva": 63744, "native_rva": 63872, "fallback_rva": 63082, "resume_rva": 60981}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 3]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de909fdffff`
native_hex: `b801000000e9abf4ffff`

## Record 206

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 60992, "guard_rva": 63888, "native_rva": 64016, "fallback_rva": 63119, "resume_rva": 60999}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 4]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99efcffff`
native_hex: `8b4424040fb111e92bf4ffff`

## Record 207

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 61057, "guard_rva": 64032, "native_rva": 64160, "fallback_rva": 63166, "resume_rva": 61063}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 5]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93dfcffff`
native_hex: `8bc2f00fc101e9dcf3ffff`

## Record 208

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 48007, "guard_rva": 64176, "native_rva": 64304, "fallback_rva": 63201, "resume_rva": 48016}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 6]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9d0fbffff`
native_hex: `f00fb10ab800000000e952c0ffff`

## Record 209

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 48056, "guard_rva": 64320, "native_rva": 64448, "fallback_rva": 63251, "resume_rva": 48065}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 7]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de972fbffff`
native_hex: `f00fb10ab800000000e9f3bfffff`

## Record 210

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 48126, "guard_rva": 64464, "native_rva": 64592, "fallback_rva": 63301, "resume_rva": 48135}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 8]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de914fbffff`
native_hex: `f00fb10ab800000000e9a9bfffff`

## Record 211

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 48174, "guard_rva": 64608, "native_rva": 64736, "fallback_rva": 63351, "resume_rva": 48183}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 9]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9b6faffff`
native_hex: `f00fb10ab800000000e949bfffff`

## Record 212

CPUID selector v2 — VMM32.VXD. Addresses: `{"entry_rva": 48507, "guard_rva": 64752, "native_rva": 64880, "fallback_rva": 63401, "resume_rva": 48516}`. Segment: None; object: None.
Evidence: `history/386-cpuid-dispatch-v2/VMM-build.json`; JSON path `[0, "sites", 10]`.

guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de958faffff`
native_hex: `f00fb10ab800000000e906c0ffff`

## Record 1357

R2 — 1394bus.sys. Addresses: `{"entry_rva": 1402, "guard_rva": 48960, "native_rva": 49088, "fallback_rva": 44240, "resume_rva": 1408}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 0]`.

original_span: `0fc88bc86a02`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fedffff`
native_hex: `0fc88bc86a02e9b545ffff`

## Record 1358

R2 — 1394bus.sys. Addresses: `{"entry_rva": 6955, "guard_rva": 49104, "native_rva": 49232, "fallback_rva": 44272, "resume_rva": 6960}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 1]`.

original_span: `0fc88b4f78`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfecffff`
native_hex: `0fc88b4f78e9d65affff`

## Record 1359

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7102, "guard_rva": 49248, "native_rva": 49376, "fallback_rva": 44304, "resume_rva": 7112}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 2]`.

original_span: `0fc889018b8784000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fecffff`
native_hex: `0fc889018b8784000000e9d95affff`

## Record 1360

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7211, "guard_rva": 49392, "native_rva": 49520, "fallback_rva": 44336, "resume_rva": 7216}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 3]`.

original_span: `0fc88d48ff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfebffff`
native_hex: `0fc88d48ffe9b65affff`

## Record 1361

R2 — 1394bus.sys. Addresses: `{"entry_rva": 7359, "guard_rva": 49536, "native_rva": 49664, "fallback_rva": 44368, "resume_rva": 7364}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 4]`.

original_span: `0fc88a5508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96febffff`
native_hex: `0fc88a5508e9ba5affff`

## Record 1362

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8014, "guard_rva": 49680, "native_rva": 49808, "fallback_rva": 44400, "resume_rva": 8022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 5]`.

original_span: `0fc8898574ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffeaffff`
native_hex: `0fc8898574ffffffe9b95cffff`

## Record 1363

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8034, "guard_rva": 49824, "native_rva": 49952, "fallback_rva": 44432, "resume_rva": 8042}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 6]`.

original_span: `0fc8898578ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98feaffff`
native_hex: `0fc8898578ffffffe93d5cffff`

## Record 1364

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8054, "guard_rva": 49968, "native_rva": 50096, "fallback_rva": 44464, "resume_rva": 8062}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 7]`.

original_span: `0fc889857cffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91feaffff`
native_hex: `0fc889857cffffffe9c15bffff`

## Record 1365

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8074, "guard_rva": 50112, "native_rva": 50240, "fallback_rva": 44496, "resume_rva": 8079}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 8]`.

original_span: `0fc8894580`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe9ffff`
native_hex: `0fc8894580e9455bffff`

## Record 1366

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8731, "guard_rva": 50256, "native_rva": 50384, "fallback_rva": 44528, "resume_rva": 8738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 9]`.

original_span: `0fc88bf08975e4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe9ffff`
native_hex: `0fc88bf08975e4e9465dffff`

## Record 1367

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8741, "guard_rva": 50400, "native_rva": 50528, "fallback_rva": 44560, "resume_rva": 8746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 10]`.

original_span: `0fc88945e8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe8ffff`
native_hex: `0fc88945e8e9c05cffff`

## Record 1368

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8752, "guard_rva": 50544, "native_rva": 50672, "fallback_rva": 44592, "resume_rva": 8759}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 11]`.

original_span: `0fc88bc88b450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe8ffff`
native_hex: `0fc88bc88b450ce93b5cffff`

## Record 1369

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8794, "guard_rva": 50688, "native_rva": 50816, "fallback_rva": 44624, "resume_rva": 8799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 12]`.

original_span: `0fc83945e8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe7ffff`
native_hex: `0fc83945e8e9d55bffff`

## Record 1370

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8821, "guard_rva": 50832, "native_rva": 50960, "fallback_rva": 44656, "resume_rva": 8826}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 13]`.

original_span: `0fc83945e8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe7ffff`
native_hex: `0fc83945e8e9605bffff`

## Record 1371

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8862, "guard_rva": 50976, "native_rva": 51104, "fallback_rva": 44688, "resume_rva": 8869}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 14]`.

original_span: `0fc88bf08b450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe7ffff`
native_hex: `0fc88bf08b450ce9f95affff`

## Record 1372

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8910, "guard_rva": 51120, "native_rva": 51248, "fallback_rva": 44720, "resume_rva": 8917}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 15]`.

original_span: `0fc88bc88b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe6ffff`
native_hex: `0fc88bc88b430ce9995affff`

## Record 1373

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8926, "guard_rva": 51264, "native_rva": 51392, "fallback_rva": 44752, "resume_rva": 8932}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 16]`.

original_span: `0fc803c18902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe6ffff`
native_hex: `0fc803c18902e9195affff`

## Record 1374

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8976, "guard_rva": 51408, "native_rva": 51536, "fallback_rva": 44784, "resume_rva": 8983}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 17]`.

original_span: `0fc88bf08b459c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe5ffff`
native_hex: `0fc88bf08b459ce9bb59ffff`

## Record 1375

R2 — 1394bus.sys. Addresses: `{"entry_rva": 8997, "guard_rva": 51552, "native_rva": 51680, "fallback_rva": 44816, "resume_rva": 9004}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 18]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe5ffff`
native_hex: `0fc88bf08b430ce94059ffff`

## Record 1376

R2 — 1394bus.sys. Addresses: `{"entry_rva": 9016, "guard_rva": 51696, "native_rva": 51824, "fallback_rva": 44848, "resume_rva": 9022}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 19]`.

original_span: `0fc803c68902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe4ffff`
native_hex: `0fc803c68902e9c358ffff`

## Record 1377

R2 — 1394bus.sys. Addresses: `{"entry_rva": 9046, "guard_rva": 51840, "native_rva": 51968, "fallback_rva": 44880, "resume_rva": 9053}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 20]`.

original_span: `0fc88bf08b459c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe4ffff`
native_hex: `0fc88bf08b459ce95158ffff`

## Record 1378

R2 — 1394bus.sys. Addresses: `{"entry_rva": 9067, "guard_rva": 51984, "native_rva": 52112, "fallback_rva": 44912, "resume_rva": 9074}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 21]`.

original_span: `0fc88bf08b430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe3ffff`
native_hex: `0fc88bf08b430ce9d657ffff`

## Record 1379

R2 — 1394bus.sys. Addresses: `{"entry_rva": 9086, "guard_rva": 52128, "native_rva": 52256, "fallback_rva": 44944, "resume_rva": 9093}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 22]`.

original_span: `0fc803c689450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe3ffff`
native_hex: `0fc803c689450ce95957ffff`

## Record 1380

R2 — 1394bus.sys. Addresses: `{"entry_rva": 13458, "guard_rva": 52272, "native_rva": 52400, "fallback_rva": 44976, "resume_rva": 13463}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 23]`.

original_span: `0fc88b4730`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe3ffff`
native_hex: `0fc88b4730e9dd67ffff`

## Record 1381

R2 — 1394bus.sys. Addresses: `{"entry_rva": 15229, "guard_rva": 52416, "native_rva": 52544, "fallback_rva": 45008, "resume_rva": 15237}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 24]`.

original_span: `0fc88983e8280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe2ffff`
native_hex: `0fc88983e8280000e9386effff`

## Record 1382

R2 — 1394bus.sys. Addresses: `{"entry_rva": 15354, "guard_rva": 52560, "native_rva": 52688, "fallback_rva": 45040, "resume_rva": 15362}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 25]`.

original_span: `0fc88983ec280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe2ffff`
native_hex: `0fc88983ec280000e9256effff`

## Record 1383

R2 — 1394bus.sys. Addresses: `{"entry_rva": 15398, "guard_rva": 52704, "native_rva": 52832, "fallback_rva": 45072, "resume_rva": 15406}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 26]`.

original_span: `0fc83983e8280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe1ffff`
native_hex: `0fc83983e8280000e9c16dffff`

## Record 1384

R2 — 1394bus.sys. Addresses: `{"entry_rva": 15425, "guard_rva": 52848, "native_rva": 52976, "fallback_rva": 45104, "resume_rva": 15432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 27]`.

original_span: `0fc88901830e10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe1ffff`
native_hex: `0fc88901830e10e94c6dffff`

## Record 1385

R2 — 1394bus.sys. Addresses: `{"entry_rva": 16546, "guard_rva": 52992, "native_rva": 53120, "fallback_rva": 45136, "resume_rva": 16551}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 28]`.

original_span: `0fc8894308`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe0ffff`
native_hex: `0fc8894308e91d71ffff`

## Record 1386

R2 — 1394bus.sys. Addresses: `{"entry_rva": 16763, "guard_rva": 53136, "native_rva": 53264, "fallback_rva": 45168, "resume_rva": 16768}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 29]`.

original_span: `0fc889430c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe0ffff`
native_hex: `0fc889430ce96671ffff`

## Record 1387

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18018, "guard_rva": 53280, "native_rva": 53408, "fallback_rva": 45200, "resume_rva": 18025}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 30]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe0ffff`
native_hex: `0fc8a900000080e9bd75ffff`

## Record 1388

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18035, "guard_rva": 53424, "native_rva": 53552, "fallback_rva": 45232, "resume_rva": 18040}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 31]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fdfffff`
native_hex: `0fc8894508e93e75ffff`

## Record 1389

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18112, "guard_rva": 53568, "native_rva": 53696, "fallback_rva": 45264, "resume_rva": 18117}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 32]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fdfffff`
native_hex: `0fc8894508e9fb74ffff`

## Record 1390

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18374, "guard_rva": 53712, "native_rva": 53840, "fallback_rva": 45296, "resume_rva": 18379}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 33]`.

original_span: `0fc88b4e58`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdeffff`
native_hex: `0fc88b4e58e97175ffff`

## Record 1391

R2 — 1394bus.sys. Addresses: `{"entry_rva": 18621, "guard_rva": 53856, "native_rva": 53984, "fallback_rva": 45328, "resume_rva": 18626}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 34]`.

original_span: `0fc88b4e6c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdeffff`
native_hex: `0fc88b4e6ce9d875ffff`

## Record 1392

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21050, "guard_rva": 54000, "native_rva": 54128, "fallback_rva": 45360, "resume_rva": 21056}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 35]`.

original_span: `0fc833d28bf0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfddffff`
native_hex: `0fc833d28bf0e9c57effff`

## Record 1393

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21644, "guard_rva": 54144, "native_rva": 54272, "fallback_rva": 45392, "resume_rva": 21651}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 36]`.

original_span: `0fc833d289450c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fddffff`
native_hex: `0fc833d289450ce98780ffff`

## Record 1394

R2 — 1394bus.sys. Addresses: `{"entry_rva": 21775, "guard_rva": 54288, "native_rva": 54416, "fallback_rva": 45424, "resume_rva": 21780}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 37]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffdcffff`
native_hex: `0fc889466ce97a80ffff`

## Record 1395

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22247, "guard_rva": 54432, "native_rva": 54560, "fallback_rva": 45456, "resume_rva": 22252}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 38]`.

original_span: `0fc88b4df0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fdcffff`
native_hex: `0fc88b4df0e9c281ffff`

## Record 1396

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22473, "guard_rva": 54576, "native_rva": 54704, "fallback_rva": 45488, "resume_rva": 22483}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 39]`.

original_span: `0fc88bcf8986ec280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fdcffff`
native_hex: `0fc88bcf8986ec280000e91482ffff`

## Record 1397

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22545, "guard_rva": 54720, "native_rva": 54848, "fallback_rva": 45520, "resume_rva": 22553}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 40]`.

original_span: `0fc88986ec280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdbffff`
native_hex: `0fc88986ec280000e9cc81ffff`

## Record 1398

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22729, "guard_rva": 54864, "native_rva": 54992, "fallback_rva": 45552, "resume_rva": 22737}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 41]`.

original_span: `0fc88986f0280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdbffff`
native_hex: `0fc88986f0280000e9f481ffff`

## Record 1399

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22807, "guard_rva": 55008, "native_rva": 55136, "fallback_rva": 45584, "resume_rva": 22815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 42]`.

original_span: `0fc88986f0280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdaffff`
native_hex: `0fc88986f0280000e9b281ffff`

## Record 1400

R2 — 1394bus.sys. Addresses: `{"entry_rva": 22879, "guard_rva": 55152, "native_rva": 55280, "fallback_rva": 45616, "resume_rva": 22887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 43]`.

original_span: `0fc88981ec280000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdaffff`
native_hex: `0fc88981ec280000e96a81ffff`

## Record 1401

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25127, "guard_rva": 55296, "native_rva": 55424, "fallback_rva": 45648, "resume_rva": 25134}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 44]`.

original_span: `0fc8bf80060000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd9ffff`
native_hex: `0fc8bf80060000e9a289ffff`

## Record 1402

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25432, "guard_rva": 55440, "native_rva": 55568, "fallback_rva": 45680, "resume_rva": 25437}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 45]`.

original_span: `0fc8394604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd9ffff`
native_hex: `0fc8394604e9438affff`

## Record 1403

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25708, "guard_rva": 55584, "native_rva": 55712, "fallback_rva": 45712, "resume_rva": 25715}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 46]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd9ffff`
native_hex: `0fc8890183c104e9c78affff`

## Record 1404

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25732, "guard_rva": 55728, "native_rva": 55856, "fallback_rva": 45744, "resume_rva": 25739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 47]`.

original_span: `0fc8890183c104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd8ffff`
native_hex: `0fc8890183c104e94f8affff`

## Record 1405

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25763, "guard_rva": 55872, "native_rva": 56000, "fallback_rva": 45776, "resume_rva": 25768}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 48]`.

original_span: `0fc88b5378`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd8ffff`
native_hex: `0fc88b5378e9de89ffff`

## Record 1406

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25791, "guard_rva": 56016, "native_rva": 56144, "fallback_rva": 45808, "resume_rva": 25796}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 49]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd7ffff`
native_hex: `0fc8894508e96a89ffff`

## Record 1407

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25817, "guard_rva": 56160, "native_rva": 56288, "fallback_rva": 45840, "resume_rva": 25822}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 50]`.

original_span: `0fc8894660`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd7ffff`
native_hex: `0fc8894660e9f488ffff`

## Record 1408

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25831, "guard_rva": 56304, "native_rva": 56432, "fallback_rva": 45872, "resume_rva": 25836}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 51]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd6ffff`
native_hex: `0fc8894508e97288ffff`

## Record 1409

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25857, "guard_rva": 56448, "native_rva": 56576, "fallback_rva": 45904, "resume_rva": 25862}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 52]`.

original_span: `0fc889463c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd6ffff`
native_hex: `0fc889463ce9fc87ffff`

## Record 1410

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25871, "guard_rva": 56592, "native_rva": 56720, "fallback_rva": 45936, "resume_rva": 25876}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 53]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd5ffff`
native_hex: `0fc8894508e97a87ffff`

## Record 1411

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25897, "guard_rva": 56736, "native_rva": 56864, "fallback_rva": 45968, "resume_rva": 25902}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 54]`.

original_span: `0fc8894628`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd5ffff`
native_hex: `0fc8894628e90487ffff`

## Record 1412

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25911, "guard_rva": 56880, "native_rva": 57008, "fallback_rva": 46000, "resume_rva": 25916}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 55]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd5ffff`
native_hex: `0fc8894508e98286ffff`

## Record 1413

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25937, "guard_rva": 57024, "native_rva": 57152, "fallback_rva": 46032, "resume_rva": 25942}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 56]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd4ffff`
native_hex: `0fc8894614e90c86ffff`

## Record 1414

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25950, "guard_rva": 57168, "native_rva": 57296, "fallback_rva": 46064, "resume_rva": 25955}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 57]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd4ffff`
native_hex: `0fc8894508e98985ffff`

## Record 1415

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25976, "guard_rva": 57312, "native_rva": 57440, "fallback_rva": 46096, "resume_rva": 25981}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 58]`.

original_span: `0fc88b55fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd3ffff`
native_hex: `0fc88b55fce91385ffff`

## Record 1416

R2 — 1394bus.sys. Addresses: `{"entry_rva": 25992, "guard_rva": 57456, "native_rva": 57584, "fallback_rva": 46128, "resume_rva": 25997}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 59]`.

original_span: `0fc88b4b70`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd3ffff`
native_hex: `0fc88b4b70e99384ffff`

## Record 1417

R2 — 1394bus.sys. Addresses: `{"entry_rva": 26209, "guard_rva": 57600, "native_rva": 57728, "fallback_rva": 46160, "resume_rva": 26216}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 60]`.

original_span: `0fc86831333934`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd2ffff`
native_hex: `0fc86831333934e9dc84ffff`

## Record 1418

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29114, "guard_rva": 57744, "native_rva": 57872, "fallback_rva": 46192, "resume_rva": 29119}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 61]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd2ffff`
native_hex: `0fc8894508e9a58fffff`

## Record 1419

R2 — 1394bus.sys. Addresses: `{"entry_rva": 29140, "guard_rva": 57888, "native_rva": 58016, "fallback_rva": 46224, "resume_rva": 29145}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 62]`.

original_span: `0fc8568903`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd2ffff`
native_hex: `0fc8568903e92f8fffff`

## Record 1420

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30294, "guard_rva": 58032, "native_rva": 58160, "fallback_rva": 46256, "resume_rva": 30299}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 63]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd1ffff`
native_hex: `0fc8894508e92193ffff`

## Record 1421

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30349, "guard_rva": 58176, "native_rva": 58304, "fallback_rva": 46288, "resume_rva": 30354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 64]`.

original_span: `0fc88d4dd8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd1ffff`
native_hex: `0fc88d4dd8e9c892ffff`

## Record 1422

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30810, "guard_rva": 58320, "native_rva": 58448, "fallback_rva": 46320, "resume_rva": 30815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 65]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd0ffff`
native_hex: `0fc8894508e90594ffff`

## Record 1423

R2 — 1394bus.sys. Addresses: `{"entry_rva": 30865, "guard_rva": 58464, "native_rva": 58592, "fallback_rva": 46352, "resume_rva": 30870}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 66]`.

original_span: `0fc88d4dd8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd0ffff`
native_hex: `0fc88d4dd8e9ac93ffff`

## Record 1424

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31119, "guard_rva": 58608, "native_rva": 58736, "fallback_rva": 46384, "resume_rva": 31126}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 67]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfcfffff`
native_hex: `0fc8a900000080e91a94ffff`

## Record 1425

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31259, "guard_rva": 58752, "native_rva": 58880, "fallback_rva": 46416, "resume_rva": 31266}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 68]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fcfffff`
native_hex: `0fc8a900000080e91694ffff`

## Record 1426

R2 — 1394bus.sys. Addresses: `{"entry_rva": 31683, "guard_rva": 58896, "native_rva": 59024, "fallback_rva": 46448, "resume_rva": 31690}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 69]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffceffff`
native_hex: `0fc8a900000080e92e95ffff`

## Record 1427

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32214, "guard_rva": 59040, "native_rva": 59168, "fallback_rva": 46480, "resume_rva": 32219}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 70]`.

original_span: `0fc88b5754`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fceffff`
native_hex: `0fc88b5754e9b196ffff`

## Record 1428

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32314, "guard_rva": 59184, "native_rva": 59312, "fallback_rva": 46512, "resume_rva": 32319}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 71]`.

original_span: `0fc88945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fceffff`
native_hex: `0fc88945f4e98596ffff`

## Record 1429

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32613, "guard_rva": 59328, "native_rva": 59456, "fallback_rva": 46544, "resume_rva": 32618}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 72]`.

original_span: `0fc88d0c81`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afcdffff`
native_hex: `0fc88d0c81e92097ffff`

## Record 1430

R2 — 1394bus.sys. Addresses: `{"entry_rva": 32683, "guard_rva": 59472, "native_rva": 59600, "fallback_rva": 46576, "resume_rva": 32688}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 73]`.

original_span: `0fc88945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fcdffff`
native_hex: `0fc88945f4e9d696ffff`

## Record 1431

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33044, "guard_rva": 59616, "native_rva": 59744, "fallback_rva": 46608, "resume_rva": 33049}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 74]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfccffff`
native_hex: `0fc8c1e002e9af97ffff`

## Record 1432

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33085, "guard_rva": 59760, "native_rva": 59888, "fallback_rva": 46640, "resume_rva": 33090}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 75]`.

original_span: `0fc88b4e54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fccffff`
native_hex: `0fc88b4e54e94897ffff`

## Record 1433

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33146, "guard_rva": 59904, "native_rva": 60032, "fallback_rva": 46672, "resume_rva": 33151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 76]`.

original_span: `0fc88945f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efcbffff`
native_hex: `0fc88945f4e9f596ffff`

## Record 1434

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33377, "guard_rva": 60048, "native_rva": 60176, "fallback_rva": 46704, "resume_rva": 33382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 77]`.

original_span: `0fc88b4e54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fcbffff`
native_hex: `0fc88b4e54e94c97ffff`

## Record 1435

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33408, "guard_rva": 60192, "native_rva": 60320, "fallback_rva": 46736, "resume_rva": 33413}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 78]`.

original_span: `0fc88b55ec`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fcbffff`
native_hex: `0fc88b55ece9db96ffff`

## Record 1436

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33443, "guard_rva": 60336, "native_rva": 60464, "fallback_rva": 46768, "resume_rva": 33448}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 79]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fcaffff`
native_hex: `0fc8c1e002e96e96ffff`

## Record 1437

R2 — 1394bus.sys. Addresses: `{"entry_rva": 33503, "guard_rva": 60480, "native_rva": 60608, "fallback_rva": 46800, "resume_rva": 33508}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 80]`.

original_span: `0fc88b7508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fcaffff`
native_hex: `0fc88b7508e91a96ffff`

## Record 1438

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35139, "guard_rva": 60624, "native_rva": 60752, "fallback_rva": 46832, "resume_rva": 35147}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 81]`.

original_span: `0fc88987a0030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfc9ffff`
native_hex: `0fc88987a0030000e9ee9bffff`

## Record 1439

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35159, "guard_rva": 60768, "native_rva": 60896, "fallback_rva": 46864, "resume_rva": 35164}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 82]`.

original_span: `0fc88b750c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fc9ffff`
native_hex: `0fc88b750ce9729bffff`

## Record 1440

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35547, "guard_rva": 60912, "native_rva": 61040, "fallback_rva": 46896, "resume_rva": 35555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 83]`.

original_span: `0fc88d8fa4030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfc8ffff`
native_hex: `0fc88d8fa4030000e9669cffff`

## Record 1441

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35636, "guard_rva": 61056, "native_rva": 61184, "fallback_rva": 46928, "resume_rva": 35641}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 84]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fc8ffff`
native_hex: `0fc88b4d14e92f9cffff`

## Record 1442

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35842, "guard_rva": 61200, "native_rva": 61328, "fallback_rva": 46960, "resume_rva": 35847}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 85]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffc7ffff`
native_hex: `0fc8894664e96d9cffff`

## Record 1443

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35858, "guard_rva": 61344, "native_rva": 61472, "fallback_rva": 46992, "resume_rva": 35863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 86]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fc7ffff`
native_hex: `0fc889466ce9ed9bffff`

## Record 1444

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35889, "guard_rva": 61488, "native_rva": 61616, "fallback_rva": 47024, "resume_rva": 35894}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 87]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fc7ffff`
native_hex: `0fc8894664e97c9bffff`

## Record 1445

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35902, "guard_rva": 61632, "native_rva": 61760, "fallback_rva": 47056, "resume_rva": 35907}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 88]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afc6ffff`
native_hex: `0fc889466ce9f99affff`

## Record 1446

R2 — 1394bus.sys. Addresses: `{"entry_rva": 35955, "guard_rva": 61776, "native_rva": 61904, "fallback_rva": 47088, "resume_rva": 35960}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 89]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fc6ffff`
native_hex: `0fc88b4d14e99e9affff`

## Record 1447

R2 — 1394bus.sys. Addresses: `{"entry_rva": 36279, "guard_rva": 61920, "native_rva": 62048, "fallback_rva": 47120, "resume_rva": 36284}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 90]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfc5ffff`
native_hex: `0fc8894664e9529bffff`

## Record 1448

R2 — 1394bus.sys. Addresses: `{"entry_rva": 36295, "guard_rva": 62064, "native_rva": 62192, "fallback_rva": 47152, "resume_rva": 36301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 91]`.

original_span: `0fc8837d0c1f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fc5ffff`
native_hex: `0fc8837d0c1fe9d29affff`

## Record 1449

R2 — 1394bus.sys. Addresses: `{"entry_rva": 36326, "guard_rva": 62208, "native_rva": 62336, "fallback_rva": 47184, "resume_rva": 36331}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 92]`.

original_span: `0fc8894664`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efc4ffff`
native_hex: `0fc8894664e9619affff`

## Record 1450

R2 — 1394bus.sys. Addresses: `{"entry_rva": 36339, "guard_rva": 62352, "native_rva": 62480, "fallback_rva": 47216, "resume_rva": 36344}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 93]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fc4ffff`
native_hex: `0fc889466ce9de99ffff`

## Record 1451

R2 — 1394bus.sys. Addresses: `{"entry_rva": 36400, "guard_rva": 62496, "native_rva": 62624, "fallback_rva": 47248, "resume_rva": 36405}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 94]`.

original_span: `0fc88b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fc4ffff`
native_hex: `0fc88b4d14e98b99ffff`

## Record 1452

R2 — 1394bus.sys. Addresses: `{"entry_rva": 37130, "guard_rva": 62640, "native_rva": 62768, "fallback_rva": 47280, "resume_rva": 37135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 95]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fc3ffff`
native_hex: `0fc88b4dfce9d59bffff`

## Record 1453

R2 — 1394bus.sys. Addresses: `{"entry_rva": 37209, "guard_rva": 62784, "native_rva": 62912, "fallback_rva": 47312, "resume_rva": 37215}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 96]`.

original_span: `0fc85689466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fc3ffff`
native_hex: `0fc85689466ce9949bffff`

## Record 1454

R2 — 1394bus.sys. Addresses: `{"entry_rva": 37743, "guard_rva": 62928, "native_rva": 63056, "fallback_rva": 47344, "resume_rva": 37751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 97]`.

original_span: `0fc88d9fa0030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfc2ffff`
native_hex: `0fc88d9fa0030000e91a9dffff`

## Record 1455

R2 — 1394bus.sys. Addresses: `{"entry_rva": 37765, "guard_rva": 63072, "native_rva": 63200, "fallback_rva": 47376, "resume_rva": 37773}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 98]`.

original_span: `0fc88987a4030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fc2ffff`
native_hex: `0fc88987a4030000e9a09cffff`

## Record 1456

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38375, "guard_rva": 63216, "native_rva": 63344, "fallback_rva": 47408, "resume_rva": 38383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 99]`.

original_span: `0fc88d8fa0030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfc1ffff`
native_hex: `0fc88d8fa0030000e9729effff`

## Record 1457

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38397, "guard_rva": 63360, "native_rva": 63488, "fallback_rva": 47440, "resume_rva": 38405}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 100]`.

original_span: `0fc88987a4030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fc1ffff`
native_hex: `0fc88987a4030000e9f89dffff`

## Record 1458

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38428, "guard_rva": 63504, "native_rva": 63632, "fallback_rva": 47472, "resume_rva": 38438}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 101]`.

original_span: `0fc833d2898798030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffc0ffff`
native_hex: `0fc833d2898798030000e9879dffff`

## Record 1459

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38601, "guard_rva": 63648, "native_rva": 63776, "fallback_rva": 47504, "resume_rva": 38608}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 102]`.

original_span: `0fc833d28b4d14`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fc0ffff`
native_hex: `0fc833d28b4d14e9a49dffff`

## Record 1460

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38823, "guard_rva": 63792, "native_rva": 63920, "fallback_rva": 47536, "resume_rva": 38828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 103]`.

original_span: `0fc88b550c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fc0ffff`
native_hex: `0fc88b550ce9f29dffff`

## Record 1461

R2 — 1394bus.sys. Addresses: `{"entry_rva": 38839, "guard_rva": 63936, "native_rva": 64064, "fallback_rva": 47568, "resume_rva": 38846}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 104]`.

original_span: `0fc88901897a54`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afbfffff`
native_hex: `0fc88901897a54e9729dffff`

## Record 1462

R2 — 1394bus.sys. Addresses: `{"entry_rva": 39323, "guard_rva": 64080, "native_rva": 64208, "fallback_rva": 47600, "resume_rva": 39331}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 105]`.

original_span: `0fc88d8f98030000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fbfffff`
native_hex: `0fc88d8f98030000e9c69effff`

## Record 1463

R2 — 1394bus.sys. Addresses: `{"entry_rva": 39439, "guard_rva": 64224, "native_rva": 64352, "fallback_rva": 47632, "resume_rva": 39444}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "sites", 106]`.

original_span: `0fc889466c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfbeffff`
native_hex: `0fc889466ce9aa9effff`

## Record 1464

R2 — 1394bus.sys. Addresses: `{"rva": 1402}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 0]`.

original_span: `0fc88bc86a02`
fallback_hex: `9c86e0c1c01086e09d8bc86a02e99e58ffff`

## Record 1465

R2 — 1394bus.sys. Addresses: `{"rva": 6955}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 1]`.

original_span: `0fc88b4f78`
fallback_hex: `9c86e0c1c01086e09d8b4f78e92f6effff`

## Record 1466

R2 — 1394bus.sys. Addresses: `{"rva": 7102}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 2]`.

original_span: `0fc889018b8784000000`
fallback_hex: `9c86e0c1c01086e09d89018b8784000000e9a26effff`

## Record 1467

R2 — 1394bus.sys. Addresses: `{"rva": 7211}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 3]`.

original_span: `0fc88d48ff`
fallback_hex: `9c86e0c1c01086e09d8d48ffe9ef6effff`

## Record 1468

R2 — 1394bus.sys. Addresses: `{"rva": 7359}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 4]`.

original_span: `0fc88a5508`
fallback_hex: `9c86e0c1c01086e09d8a5508e9636fffff`

## Record 1469

R2 — 1394bus.sys. Addresses: `{"rva": 8014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 5]`.

original_span: `0fc8898574ffffff`
fallback_hex: `9c86e0c1c01086e09d898574ffffffe9d271ffff`

## Record 1470

R2 — 1394bus.sys. Addresses: `{"rva": 8034}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 6]`.

original_span: `0fc8898578ffffff`
fallback_hex: `9c86e0c1c01086e09d898578ffffffe9c671ffff`

## Record 1471

R2 — 1394bus.sys. Addresses: `{"rva": 8054}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 7]`.

original_span: `0fc889857cffffff`
fallback_hex: `9c86e0c1c01086e09d89857cffffffe9ba71ffff`

## Record 1472

R2 — 1394bus.sys. Addresses: `{"rva": 8074}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 8]`.

original_span: `0fc8894580`
fallback_hex: `9c86e0c1c01086e09d894580e9ae71ffff`

## Record 1473

R2 — 1394bus.sys. Addresses: `{"rva": 8731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 9]`.

original_span: `0fc88bf08975e4`
fallback_hex: `9c86e0c1c01086e09d8bf08975e4e91f74ffff`

## Record 1474

R2 — 1394bus.sys. Addresses: `{"rva": 8741}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 10]`.

original_span: `0fc88945e8`
fallback_hex: `9c86e0c1c01086e09d8945e8e90974ffff`

## Record 1475

R2 — 1394bus.sys. Addresses: `{"rva": 8752}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 11]`.

original_span: `0fc88bc88b450c`
fallback_hex: `9c86e0c1c01086e09d8bc88b450ce9f473ffff`

## Record 1476

R2 — 1394bus.sys. Addresses: `{"rva": 8794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 12]`.

original_span: `0fc83945e8`
fallback_hex: `9c86e0c1c01086e09d3945e8e9fe73ffff`

## Record 1477

R2 — 1394bus.sys. Addresses: `{"rva": 8821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 13]`.

original_span: `0fc83945e8`
fallback_hex: `9c86e0c1c01086e09d3945e8e9f973ffff`

## Record 1478

R2 — 1394bus.sys. Addresses: `{"rva": 8862}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 14]`.

original_span: `0fc88bf08b450c`
fallback_hex: `9c86e0c1c01086e09d8bf08b450ce90274ffff`

## Record 1479

R2 — 1394bus.sys. Addresses: `{"rva": 8910}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 15]`.

original_span: `0fc88bc88b430c`
fallback_hex: `9c86e0c1c01086e09d8bc88b430ce91274ffff`

## Record 1480

R2 — 1394bus.sys. Addresses: `{"rva": 8926}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 16]`.

original_span: `0fc803c18902`
fallback_hex: `9c86e0c1c01086e09d03c18902e90274ffff`

## Record 1481

R2 — 1394bus.sys. Addresses: `{"rva": 8976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 17]`.

original_span: `0fc88bf08b459c`
fallback_hex: `9c86e0c1c01086e09d8bf08b459ce91474ffff`

## Record 1482

R2 — 1394bus.sys. Addresses: `{"rva": 8997}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 18]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce90974ffff`

## Record 1483

R2 — 1394bus.sys. Addresses: `{"rva": 9016}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 19]`.

original_span: `0fc803c68902`
fallback_hex: `9c86e0c1c01086e09d03c68902e9fc73ffff`

## Record 1484

R2 — 1394bus.sys. Addresses: `{"rva": 9046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 20]`.

original_span: `0fc88bf08b459c`
fallback_hex: `9c86e0c1c01086e09d8bf08b459ce9fa73ffff`

## Record 1485

R2 — 1394bus.sys. Addresses: `{"rva": 9067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 21]`.

original_span: `0fc88bf08b430c`
fallback_hex: `9c86e0c1c01086e09d8bf08b430ce9ef73ffff`

## Record 1486

R2 — 1394bus.sys. Addresses: `{"rva": 9086}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 22]`.

original_span: `0fc803c689450c`
fallback_hex: `9c86e0c1c01086e09d03c689450ce9e273ffff`

## Record 1487

R2 — 1394bus.sys. Addresses: `{"rva": 13458}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 23]`.

original_span: `0fc88b4730`
fallback_hex: `9c86e0c1c01086e09d8b4730e9d684ffff`

## Record 1488

R2 — 1394bus.sys. Addresses: `{"rva": 15229}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 24]`.

original_span: `0fc88983e8280000`
fallback_hex: `9c86e0c1c01086e09d8983e8280000e9a18bffff`

## Record 1489

R2 — 1394bus.sys. Addresses: `{"rva": 15354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 25]`.

original_span: `0fc88983ec280000`
fallback_hex: `9c86e0c1c01086e09d8983ec280000e9fe8bffff`

## Record 1490

R2 — 1394bus.sys. Addresses: `{"rva": 15398}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 26]`.

original_span: `0fc83983e8280000`
fallback_hex: `9c86e0c1c01086e09d3983e8280000e90a8cffff`

## Record 1491

R2 — 1394bus.sys. Addresses: `{"rva": 15425}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 27]`.

original_span: `0fc88901830e10`
fallback_hex: `9c86e0c1c01086e09d8901830e10e9058cffff`

## Record 1492

R2 — 1394bus.sys. Addresses: `{"rva": 16546}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 28]`.

original_span: `0fc8894308`
fallback_hex: `9c86e0c1c01086e09d894308e94690ffff`

## Record 1493

R2 — 1394bus.sys. Addresses: `{"rva": 16763}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 29]`.

original_span: `0fc889430c`
fallback_hex: `9c86e0c1c01086e09d89430ce9ff90ffff`

## Record 1494

R2 — 1394bus.sys. Addresses: `{"rva": 18018}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 30]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9c695ffff`

## Record 1495

R2 — 1394bus.sys. Addresses: `{"rva": 18035}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 31]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9b795ffff`

## Record 1496

R2 — 1394bus.sys. Addresses: `{"rva": 18112}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 32]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9e495ffff`

## Record 1497

R2 — 1394bus.sys. Addresses: `{"rva": 18374}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 33]`.

original_span: `0fc88b4e58`
fallback_hex: `9c86e0c1c01086e09d8b4e58e9ca96ffff`

## Record 1498

R2 — 1394bus.sys. Addresses: `{"rva": 18621}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 34]`.

original_span: `0fc88b4e6c`
fallback_hex: `9c86e0c1c01086e09d8b4e6ce9a197ffff`

## Record 1499

R2 — 1394bus.sys. Addresses: `{"rva": 21050}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 35]`.

original_span: `0fc833d28bf0`
fallback_hex: `9c86e0c1c01086e09d33d28bf0e9fea0ffff`

## Record 1500

R2 — 1394bus.sys. Addresses: `{"rva": 21644}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 36]`.

original_span: `0fc833d289450c`
fallback_hex: `9c86e0c1c01086e09d33d289450ce930a3ffff`

## Record 1501

R2 — 1394bus.sys. Addresses: `{"rva": 21775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 37]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce993a3ffff`

## Record 1502

R2 — 1394bus.sys. Addresses: `{"rva": 22247}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 38]`.

original_span: `0fc88b4df0`
fallback_hex: `9c86e0c1c01086e09d8b4df0e94ba5ffff`

## Record 1503

R2 — 1394bus.sys. Addresses: `{"rva": 22473}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 39]`.

original_span: `0fc88bcf8986ec280000`
fallback_hex: `9c86e0c1c01086e09d8bcf8986ec280000e90da6ffff`

## Record 1504

R2 — 1394bus.sys. Addresses: `{"rva": 22545}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 40]`.

original_span: `0fc88986ec280000`
fallback_hex: `9c86e0c1c01086e09d8986ec280000e935a6ffff`

## Record 1505

R2 — 1394bus.sys. Addresses: `{"rva": 22729}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 41]`.

original_span: `0fc88986f0280000`
fallback_hex: `9c86e0c1c01086e09d8986f0280000e9cda6ffff`

## Record 1506

R2 — 1394bus.sys. Addresses: `{"rva": 22807}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 42]`.

original_span: `0fc88986f0280000`
fallback_hex: `9c86e0c1c01086e09d8986f0280000e9fba6ffff`

## Record 1507

R2 — 1394bus.sys. Addresses: `{"rva": 22879}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 43]`.

original_span: `0fc88981ec280000`
fallback_hex: `9c86e0c1c01086e09d8981ec280000e923a7ffff`

## Record 1508

R2 — 1394bus.sys. Addresses: `{"rva": 25127}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 44]`.

original_span: `0fc8bf80060000`
fallback_hex: `9c86e0c1c01086e09dbf80060000e9cbafffff`

## Record 1509

R2 — 1394bus.sys. Addresses: `{"rva": 25432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 45]`.

original_span: `0fc8394604`
fallback_hex: `9c86e0c1c01086e09d394604e9dcb0ffff`

## Record 1510

R2 — 1394bus.sys. Addresses: `{"rva": 25708}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 46]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e9d0b1ffff`

## Record 1511

R2 — 1394bus.sys. Addresses: `{"rva": 25732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 47]`.

original_span: `0fc8890183c104`
fallback_hex: `9c86e0c1c01086e09d890183c104e9c8b1ffff`

## Record 1512

R2 — 1394bus.sys. Addresses: `{"rva": 25763}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 48]`.

original_span: `0fc88b5378`
fallback_hex: `9c86e0c1c01086e09d8b5378e9c7b1ffff`

## Record 1513

R2 — 1394bus.sys. Addresses: `{"rva": 25791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 49]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9c3b1ffff`

## Record 1514

R2 — 1394bus.sys. Addresses: `{"rva": 25817}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 50]`.

original_span: `0fc8894660`
fallback_hex: `9c86e0c1c01086e09d894660e9bdb1ffff`

## Record 1515

R2 — 1394bus.sys. Addresses: `{"rva": 25831}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 51]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9abb1ffff`

## Record 1516

R2 — 1394bus.sys. Addresses: `{"rva": 25857}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 52]`.

original_span: `0fc889463c`
fallback_hex: `9c86e0c1c01086e09d89463ce9a5b1ffff`

## Record 1517

R2 — 1394bus.sys. Addresses: `{"rva": 25871}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 53]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e993b1ffff`

## Record 1518

R2 — 1394bus.sys. Addresses: `{"rva": 25897}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 54]`.

original_span: `0fc8894628`
fallback_hex: `9c86e0c1c01086e09d894628e98db1ffff`

## Record 1519

R2 — 1394bus.sys. Addresses: `{"rva": 25911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 55]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e97bb1ffff`

## Record 1520

R2 — 1394bus.sys. Addresses: `{"rva": 25937}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 56]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e975b1ffff`

## Record 1521

R2 — 1394bus.sys. Addresses: `{"rva": 25950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 57]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e962b1ffff`

## Record 1522

R2 — 1394bus.sys. Addresses: `{"rva": 25976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 58]`.

original_span: `0fc88b55fc`
fallback_hex: `9c86e0c1c01086e09d8b55fce95cb1ffff`

## Record 1523

R2 — 1394bus.sys. Addresses: `{"rva": 25992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 59]`.

original_span: `0fc88b4b70`
fallback_hex: `9c86e0c1c01086e09d8b4b70e94cb1ffff`

## Record 1524

R2 — 1394bus.sys. Addresses: `{"rva": 26209}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 60]`.

original_span: `0fc86831333934`
fallback_hex: `9c86e0c1c01086e09d6831333934e905b2ffff`

## Record 1525

R2 — 1394bus.sys. Addresses: `{"rva": 29114}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 61]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e93ebdffff`

## Record 1526

R2 — 1394bus.sys. Addresses: `{"rva": 29140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 62]`.

original_span: `0fc8568903`
fallback_hex: `9c86e0c1c01086e09d568903e938bdffff`

## Record 1527

R2 — 1394bus.sys. Addresses: `{"rva": 30294}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 63]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e99ac1ffff`

## Record 1528

R2 — 1394bus.sys. Addresses: `{"rva": 30349}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 64]`.

original_span: `0fc88d4dd8`
fallback_hex: `9c86e0c1c01086e09d8d4dd8e9b1c1ffff`

## Record 1529

R2 — 1394bus.sys. Addresses: `{"rva": 30810}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 65]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e95ec3ffff`

## Record 1530

R2 — 1394bus.sys. Addresses: `{"rva": 30865}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 66]`.

original_span: `0fc88d4dd8`
fallback_hex: `9c86e0c1c01086e09d8d4dd8e975c3ffff`

## Record 1531

R2 — 1394bus.sys. Addresses: `{"rva": 31119}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 67]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e953c4ffff`

## Record 1532

R2 — 1394bus.sys. Addresses: `{"rva": 31259}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 68]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9bfc4ffff`

## Record 1533

R2 — 1394bus.sys. Addresses: `{"rva": 31683}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 69]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e947c6ffff`

## Record 1534

R2 — 1394bus.sys. Addresses: `{"rva": 32214}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 70]`.

original_span: `0fc88b5754`
fallback_hex: `9c86e0c1c01086e09d8b5754e93ac8ffff`

## Record 1535

R2 — 1394bus.sys. Addresses: `{"rva": 32314}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 71]`.

original_span: `0fc88945f4`
fallback_hex: `9c86e0c1c01086e09d8945f4e97ec8ffff`

## Record 1536

R2 — 1394bus.sys. Addresses: `{"rva": 32613}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 72]`.

original_span: `0fc88d0c81`
fallback_hex: `9c86e0c1c01086e09d8d0c81e989c9ffff`

## Record 1537

R2 — 1394bus.sys. Addresses: `{"rva": 32683}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 73]`.

original_span: `0fc88945f4`
fallback_hex: `9c86e0c1c01086e09d8945f4e9afc9ffff`

## Record 1538

R2 — 1394bus.sys. Addresses: `{"rva": 33044}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 74]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e9f8caffff`

## Record 1539

R2 — 1394bus.sys. Addresses: `{"rva": 33085}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 75]`.

original_span: `0fc88b4e54`
fallback_hex: `9c86e0c1c01086e09d8b4e54e901cbffff`

## Record 1540

R2 — 1394bus.sys. Addresses: `{"rva": 33146}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 76]`.

original_span: `0fc88945f4`
fallback_hex: `9c86e0c1c01086e09d8945f4e91ecbffff`

## Record 1541

R2 — 1394bus.sys. Addresses: `{"rva": 33377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 77]`.

original_span: `0fc88b4e54`
fallback_hex: `9c86e0c1c01086e09d8b4e54e9e5cbffff`

## Record 1542

R2 — 1394bus.sys. Addresses: `{"rva": 33408}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 78]`.

original_span: `0fc88b55ec`
fallback_hex: `9c86e0c1c01086e09d8b55ece9e4cbffff`

## Record 1543

R2 — 1394bus.sys. Addresses: `{"rva": 33443}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 79]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e9e7cbffff`

## Record 1544

R2 — 1394bus.sys. Addresses: `{"rva": 33503}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 80]`.

original_span: `0fc88b7508`
fallback_hex: `9c86e0c1c01086e09d8b7508e903ccffff`

## Record 1545

R2 — 1394bus.sys. Addresses: `{"rva": 35139}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 81]`.

original_span: `0fc88987a0030000`
fallback_hex: `9c86e0c1c01086e09d8987a0030000e947d2ffff`

## Record 1546

R2 — 1394bus.sys. Addresses: `{"rva": 35159}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 82]`.

original_span: `0fc88b750c`
fallback_hex: `9c86e0c1c01086e09d8b750ce93bd2ffff`

## Record 1547

R2 — 1394bus.sys. Addresses: `{"rva": 35547}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 83]`.

original_span: `0fc88d8fa4030000`
fallback_hex: `9c86e0c1c01086e09d8d8fa4030000e99fd3ffff`

## Record 1548

R2 — 1394bus.sys. Addresses: `{"rva": 35636}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 84]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e9d8d3ffff`

## Record 1549

R2 — 1394bus.sys. Addresses: `{"rva": 35842}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 85]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e986d4ffff`

## Record 1550

R2 — 1394bus.sys. Addresses: `{"rva": 35858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 86]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce976d4ffff`

## Record 1551

R2 — 1394bus.sys. Addresses: `{"rva": 35889}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 87]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e975d4ffff`

## Record 1552

R2 — 1394bus.sys. Addresses: `{"rva": 35902}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 88]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce962d4ffff`

## Record 1553

R2 — 1394bus.sys. Addresses: `{"rva": 35955}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 89]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e977d4ffff`

## Record 1554

R2 — 1394bus.sys. Addresses: `{"rva": 36279}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 90]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e99bd5ffff`

## Record 1555

R2 — 1394bus.sys. Addresses: `{"rva": 36295}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 91]`.

original_span: `0fc8837d0c1f`
fallback_hex: `9c86e0c1c01086e09d837d0c1fe98bd5ffff`

## Record 1556

R2 — 1394bus.sys. Addresses: `{"rva": 36326}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 92]`.

original_span: `0fc8894664`
fallback_hex: `9c86e0c1c01086e09d894664e98ad5ffff`

## Record 1557

R2 — 1394bus.sys. Addresses: `{"rva": 36339}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 93]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce977d5ffff`

## Record 1558

R2 — 1394bus.sys. Addresses: `{"rva": 36400}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 94]`.

original_span: `0fc88b4d14`
fallback_hex: `9c86e0c1c01086e09d8b4d14e994d5ffff`

## Record 1559

R2 — 1394bus.sys. Addresses: `{"rva": 37130}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 95]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce94ed8ffff`

## Record 1560

R2 — 1394bus.sys. Addresses: `{"rva": 37209}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 96]`.

original_span: `0fc85689466c`
fallback_hex: `9c86e0c1c01086e09d5689466ce97dd8ffff`

## Record 1561

R2 — 1394bus.sys. Addresses: `{"rva": 37743}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 97]`.

original_span: `0fc88d9fa0030000`
fallback_hex: `9c86e0c1c01086e09d8d9fa0030000e973daffff`

## Record 1562

R2 — 1394bus.sys. Addresses: `{"rva": 37765}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 98]`.

original_span: `0fc88987a4030000`
fallback_hex: `9c86e0c1c01086e09d8987a4030000e969daffff`

## Record 1563

R2 — 1394bus.sys. Addresses: `{"rva": 38375}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 99]`.

original_span: `0fc88d8fa0030000`
fallback_hex: `9c86e0c1c01086e09d8d8fa0030000e9abdcffff`

## Record 1564

R2 — 1394bus.sys. Addresses: `{"rva": 38397}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 100]`.

original_span: `0fc88987a4030000`
fallback_hex: `9c86e0c1c01086e09d8987a4030000e9a1dcffff`

## Record 1565

R2 — 1394bus.sys. Addresses: `{"rva": 38428}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 101]`.

original_span: `0fc833d2898798030000`
fallback_hex: `9c86e0c1c01086e09d33d2898798030000e9a0dcffff`

## Record 1566

R2 — 1394bus.sys. Addresses: `{"rva": 38601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 102]`.

original_span: `0fc833d28b4d14`
fallback_hex: `9c86e0c1c01086e09d33d28b4d14e92dddffff`

## Record 1567

R2 — 1394bus.sys. Addresses: `{"rva": 38823}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 103]`.

original_span: `0fc88b550c`
fallback_hex: `9c86e0c1c01086e09d8b550ce9ebddffff`

## Record 1568

R2 — 1394bus.sys. Addresses: `{"rva": 38839}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 104]`.

original_span: `0fc88901897a54`
fallback_hex: `9c86e0c1c01086e09d8901897a54e9dbddffff`

## Record 1569

R2 — 1394bus.sys. Addresses: `{"rva": 39323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 105]`.

original_span: `0fc88d8f98030000`
fallback_hex: `9c86e0c1c01086e09d8d8f98030000e99fdfffff`

## Record 1570

R2 — 1394bus.sys. Addresses: `{"rva": 39439}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[28, "new_changes", 106]`.

original_span: `0fc889466c`
fallback_hex: `9c86e0c1c01086e09d89466ce9f3dfffff`

## Record 1571

R2 — acpi.sys. Addresses: `{"entry_rva": 9645, "guard_rva": 88480, "native_rva": 88608, "fallback_rva": 84896, "resume_rva": 9656}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[29, "sites", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff1ffff`
native_hex: `8bd083e2fcf00fb1110f85f1ffffffe984cbfeff`

## Record 1572

R2 — acpi.sys. Addresses: `{"rva": 9645}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[29, "new_changes", 0]`.

original_span: `8bd083e2fcf00fb11175f5`
fallback_hex: `9cfa8b0189c283e2fcf08321fc39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de9e8d9feff`

## Record 1573

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1263, "guard_rva": 51168, "native_rva": 51296, "fallback_rva": 49488, "resume_rva": 1270}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 0]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff9ffff`
native_hex: `0fc889068b4604e98a3cffff`

## Record 1574

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1531, "guard_rva": 51312, "native_rva": 51440, "fallback_rva": 49520, "resume_rva": 1538}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 1]`.

original_span: `0fc889068945d0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff8ffff`
native_hex: `0fc889068945d0e9063dffff`

## Record 1575

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1566, "guard_rva": 51456, "native_rva": 51584, "fallback_rva": 49552, "resume_rva": 1573}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 2]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff8ffff`
native_hex: `0fc889068b4604e9993cffff`

## Record 1576

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1674, "guard_rva": 51600, "native_rva": 51728, "fallback_rva": 49584, "resume_rva": 1681}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 3]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bff7ffff`
native_hex: `0fc889068b4604e9753cffff`

## Record 1577

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1687, "guard_rva": 51744, "native_rva": 51872, "fallback_rva": 49616, "resume_rva": 1692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 4]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94ff7ffff`
native_hex: `0fc8894604e9f23bffff`

## Record 1578

R2 — ohci1394.sys. Addresses: `{"entry_rva": 1731, "guard_rva": 51888, "native_rva": 52016, "fallback_rva": 49648, "resume_rva": 1738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 5]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dff6ffff`
native_hex: `0fc889068b4604e98e3bffff`

## Record 1579

R2 — ohci1394.sys. Addresses: `{"entry_rva": 2123, "guard_rva": 52032, "native_rva": 52160, "fallback_rva": 49680, "resume_rva": 2131}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 6]`.

original_span: `0fc88b8b3c010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96ff6ffff`
native_hex: `0fc88b8b3c010000e9863cffff`

## Record 1580

R2 — ohci1394.sys. Addresses: `{"entry_rva": 6478, "guard_rva": 52176, "native_rva": 52304, "fallback_rva": 49712, "resume_rva": 6483}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 7]`.

original_span: `0fc8894648`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fff5ffff`
native_hex: `0fc8894648e9f94cffff`

## Record 1581

R2 — ohci1394.sys. Addresses: `{"entry_rva": 6492, "guard_rva": 52320, "native_rva": 52448, "fallback_rva": 49744, "resume_rva": 6497}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 8]`.

original_span: `0fc889464c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ff5ffff`
native_hex: `0fc889464ce9774cffff`

## Record 1582

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12138, "guard_rva": 52464, "native_rva": 52592, "fallback_rva": 49776, "resume_rva": 12145}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 9]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ff5ffff`
native_hex: `0fc889018b4104e9f561ffff`

## Record 1583

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12227, "guard_rva": 52608, "native_rva": 52736, "fallback_rva": 49808, "resume_rva": 12234}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 10]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff4ffff`
native_hex: `0fc889018b4104e9be61ffff`

## Record 1584

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12602, "guard_rva": 52752, "native_rva": 52880, "fallback_rva": 49840, "resume_rva": 12609}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 11]`.

original_span: `0fc889018b4104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff4ffff`
native_hex: `0fc889018b4104e9a562ffff`

## Record 1585

R2 — ohci1394.sys. Addresses: `{"entry_rva": 12693, "guard_rva": 52896, "native_rva": 53024, "fallback_rva": 49872, "resume_rva": 12698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 12]`.

original_span: `0fc8908901`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff3ffff`
native_hex: `0fc8908901e97062ffff`

## Record 1586

R2 — ohci1394.sys. Addresses: `{"entry_rva": 13872, "guard_rva": 53040, "native_rva": 53168, "fallback_rva": 49904, "resume_rva": 13880}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 13]`.

original_span: `0fc88b35ec7c0100`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff3ffff`
native_hex: `0fc88b35ec7c0100e97b66ffff`

## Record 1587

R2 — ohci1394.sys. Addresses: `{"entry_rva": 13903, "guard_rva": 53184, "native_rva": 53312, "fallback_rva": 49936, "resume_rva": 13911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 14]`.

original_span: `0fc88b8b28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff2ffff`
native_hex: `0fc88b8b28010000e90a66ffff`

## Record 1588

R2 — ohci1394.sys. Addresses: `{"entry_rva": 13976, "guard_rva": 53328, "native_rva": 53456, "fallback_rva": 49968, "resume_rva": 13984}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 15]`.

original_span: `0fc88b8b28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff2ffff`
native_hex: `0fc88b8b28010000e9c365ffff`

## Record 1589

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14002, "guard_rva": 53472, "native_rva": 53600, "fallback_rva": 50000, "resume_rva": 14010}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 16]`.

original_span: `0fc88b8b28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff2ffff`
native_hex: `0fc88b8b28010000e94d65ffff`

## Record 1590

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14027, "guard_rva": 53616, "native_rva": 53744, "fallback_rva": 50032, "resume_rva": 14033}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 17]`.

original_span: `0fc88bf833c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff1ffff`
native_hex: `0fc88bf833c0e9d664ffff`

## Record 1591

R2 — ohci1394.sys. Addresses: `{"entry_rva": 14077, "guard_rva": 53760, "native_rva": 53888, "fallback_rva": 50064, "resume_rva": 14085}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "sites", 18]`.

original_span: `0fc88b8b28010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92ff1ffff`
native_hex: `0fc88b8b28010000e97864ffff`

## Record 1592

R2 — ohci1394.sys. Addresses: `{"rva": 1263}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 0]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e99343ffff`

## Record 1593

R2 — ohci1394.sys. Addresses: `{"rva": 1531}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 1]`.

original_span: `0fc889068945d0`
fallback_hex: `9c86e0c1c01086e09d89068945d0e97f44ffff`

## Record 1594

R2 — ohci1394.sys. Addresses: `{"rva": 1566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 2]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e98244ffff`

## Record 1595

R2 — ohci1394.sys. Addresses: `{"rva": 1674}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 3]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9ce44ffff`

## Record 1596

R2 — ohci1394.sys. Addresses: `{"rva": 1687}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 4]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9bb44ffff`

## Record 1597

R2 — ohci1394.sys. Addresses: `{"rva": 1731}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 5]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9c744ffff`

## Record 1598

R2 — ohci1394.sys. Addresses: `{"rva": 2123}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 6]`.

original_span: `0fc88b8b3c010000`
fallback_hex: `9c86e0c1c01086e09d8b8b3c010000e92f46ffff`

## Record 1599

R2 — ohci1394.sys. Addresses: `{"rva": 6478}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 7]`.

original_span: `0fc8894648`
fallback_hex: `9c86e0c1c01086e09d894648e91257ffff`

## Record 1600

R2 — ohci1394.sys. Addresses: `{"rva": 6492}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 8]`.

original_span: `0fc889464c`
fallback_hex: `9c86e0c1c01086e09d89464ce90057ffff`

## Record 1601

R2 — ohci1394.sys. Addresses: `{"rva": 12138}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 9]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e9ee6cffff`

## Record 1602

R2 — ohci1394.sys. Addresses: `{"rva": 12227}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 10]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e9276dffff`

## Record 1603

R2 — ohci1394.sys. Addresses: `{"rva": 12602}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 11]`.

original_span: `0fc889018b4104`
fallback_hex: `9c86e0c1c01086e09d89018b4104e97e6effff`

## Record 1604

R2 — ohci1394.sys. Addresses: `{"rva": 12693}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 12]`.

original_span: `0fc8908901`
fallback_hex: `9c86e0c1c01086e09d908901e9b96effff`

## Record 1605

R2 — ohci1394.sys. Addresses: `{"rva": 13872}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 13]`.

original_span: `0fc88b35ec7c0100`
fallback_hex: `9c86e0c1c01086e09d8b35ec7c0100e93473ffff`

## Record 1606

R2 — ohci1394.sys. Addresses: `{"rva": 13903}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 14]`.

original_span: `0fc88b8b28010000`
fallback_hex: `9c86e0c1c01086e09d8b8b28010000e93373ffff`

## Record 1607

R2 — ohci1394.sys. Addresses: `{"rva": 13976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 15]`.

original_span: `0fc88b8b28010000`
fallback_hex: `9c86e0c1c01086e09d8b8b28010000e95c73ffff`

## Record 1608

R2 — ohci1394.sys. Addresses: `{"rva": 14002}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 16]`.

original_span: `0fc88b8b28010000`
fallback_hex: `9c86e0c1c01086e09d8b8b28010000e95673ffff`

## Record 1609

R2 — ohci1394.sys. Addresses: `{"rva": 14027}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 17]`.

original_span: `0fc88bf833c0`
fallback_hex: `9c86e0c1c01086e09d8bf833c0e94f73ffff`

## Record 1610

R2 — ohci1394.sys. Addresses: `{"rva": 14077}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[30, "new_changes", 18]`.

original_span: `0fc88b8b28010000`
fallback_hex: `9c86e0c1c01086e09d8b8b28010000e96173ffff`

## Record 1611

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8289, "guard_rva": 39904, "native_rva": 40032, "fallback_rva": 36336, "resume_rva": 8294}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 0]`.

original_span: `0fc8c1e002`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff1ffff`
native_hex: `0fc8c1e002e9fc83ffff`

## Record 1612

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8320, "guard_rva": 40048, "native_rva": 40176, "fallback_rva": 36368, "resume_rva": 8325}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 1]`.

original_span: `0fc8ff45f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff1ffff`
native_hex: `0fc8ff45f4e98b83ffff`

## Record 1613

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8342, "guard_rva": 40192, "native_rva": 40320, "fallback_rva": 36400, "resume_rva": 8347}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 2]`.

original_span: `0fc8ff45f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff0ffff`
native_hex: `0fc8ff45f4e91183ffff`

## Record 1614

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8364, "guard_rva": 40336, "native_rva": 40464, "fallback_rva": 36432, "resume_rva": 8373}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 3]`.

original_span: `0fc823c63d00b8a000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff0ffff`
native_hex: `0fc823c63d00b8a000e99782ffff`

## Record 1615

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8399, "guard_rva": 40480, "native_rva": 40608, "fallback_rva": 36464, "resume_rva": 8404}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 4]`.

original_span: `0fc8894104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efefffff`
native_hex: `0fc8894104e92a82ffff`

## Record 1616

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8568, "guard_rva": 40624, "native_rva": 40752, "fallback_rva": 36496, "resume_rva": 8573}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 5]`.

original_span: `0fc8894104`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fefffff`
native_hex: `0fc8894104e94382ffff`

## Record 1617

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8675, "guard_rva": 40768, "native_rva": 40896, "fallback_rva": 36528, "resume_rva": 8680}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 6]`.

original_span: `0fc8ff45f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fefffff`
native_hex: `0fc8ff45f4e91e82ffff`

## Record 1618

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8734, "guard_rva": 40912, "native_rva": 41040, "fallback_rva": 36560, "resume_rva": 8739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 7]`.

original_span: `0fc88b4de8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99feeffff`
native_hex: `0fc88b4de8e9c981ffff`

## Record 1619

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8804, "guard_rva": 41056, "native_rva": 41184, "fallback_rva": 36592, "resume_rva": 8809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 8]`.

original_span: `0fc88b4dd0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92feeffff`
native_hex: `0fc88b4dd0e97f81ffff`

## Record 1620

R2 — sbp2port.sys. Addresses: `{"entry_rva": 8990, "guard_rva": 41200, "native_rva": 41328, "fallback_rva": 36624, "resume_rva": 8996}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 9]`.

original_span: `0fc890c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfedffff`
native_hex: `0fc890c1e810e9a981ffff`

## Record 1621

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9214, "guard_rva": 41344, "native_rva": 41472, "fallback_rva": 36656, "resume_rva": 9219}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 10]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fedffff`
native_hex: `0fc8894604e9f981ffff`

## Record 1622

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9287, "guard_rva": 41488, "native_rva": 41616, "fallback_rva": 36688, "resume_rva": 9292}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 11]`.

original_span: `0fc8ff45f4`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfecffff`
native_hex: `0fc8ff45f4e9b281ffff`

## Record 1623

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9315, "guard_rva": 41632, "native_rva": 41760, "fallback_rva": 36720, "resume_rva": 9320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 12]`.

original_span: `0fc88b4de8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fecffff`
native_hex: `0fc88b4de8e93e81ffff`

## Record 1624

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9584, "guard_rva": 41776, "native_rva": 41904, "fallback_rva": 36752, "resume_rva": 9589}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 13]`.

original_span: `0fc88b7d0c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffebffff`
native_hex: `0fc88b7d0ce9bb81ffff`

## Record 1625

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9629, "guard_rva": 41920, "native_rva": 42048, "fallback_rva": 36784, "resume_rva": 9634}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 14]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98febffff`
native_hex: `0fc8c1e810e95881ffff`

## Record 1626

R2 — sbp2port.sys. Addresses: `{"entry_rva": 9962, "guard_rva": 42064, "native_rva": 42192, "fallback_rva": 36816, "resume_rva": 9969}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 15]`.

original_span: `0fc88b0ec1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91febffff`
native_hex: `0fc88b0ec1e810e91582ffff`

## Record 1627

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10554, "guard_rva": 42208, "native_rva": 42336, "fallback_rva": 36848, "resume_rva": 10559}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 16]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afeaffff`
native_hex: `0fc88b511ce9d583ffff`

## Record 1628

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10574, "guard_rva": 42352, "native_rva": 42480, "fallback_rva": 36880, "resume_rva": 10579}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 17]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93feaffff`
native_hex: `0fc88b511ce95983ffff`

## Record 1629

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10608, "guard_rva": 42496, "native_rva": 42624, "fallback_rva": 36912, "resume_rva": 10613}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 18]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe9ffff`
native_hex: `0fc88b511ce9eb82ffff`

## Record 1630

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10628, "guard_rva": 42640, "native_rva": 42768, "fallback_rva": 36944, "resume_rva": 10633}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 19]`.

original_span: `0fc88b511c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe9ffff`
native_hex: `0fc88b511ce96f82ffff`

## Record 1631

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10784, "guard_rva": 42784, "native_rva": 42912, "fallback_rva": 36976, "resume_rva": 10789}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 20]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe8ffff`
native_hex: `0fc8894610e97b82ffff`

## Record 1632

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10816, "guard_rva": 42928, "native_rva": 43056, "fallback_rva": 37008, "resume_rva": 10821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 21]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe8ffff`
native_hex: `0fc8894618e90b82ffff`

## Record 1633

R2 — sbp2port.sys. Addresses: `{"entry_rva": 10830, "guard_rva": 43072, "native_rva": 43200, "fallback_rva": 37040, "resume_rva": 10835}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 22]`.

original_span: `0fc889461c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe8ffff`
native_hex: `0fc889461ce98981ffff`

## Record 1634

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11016, "guard_rva": 43216, "native_rva": 43344, "fallback_rva": 37072, "resume_rva": 11021}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 23]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe7ffff`
native_hex: `0fc8894608e9b381ffff`

## Record 1635

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11030, "guard_rva": 43360, "native_rva": 43488, "fallback_rva": 37104, "resume_rva": 11035}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 24]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe7ffff`
native_hex: `0fc889460ce93181ffff`

## Record 1636

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11044, "guard_rva": 43504, "native_rva": 43632, "fallback_rva": 37136, "resume_rva": 11049}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 25]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe6ffff`
native_hex: `0fc8894610e9af80ffff`

## Record 1637

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11058, "guard_rva": 43648, "native_rva": 43776, "fallback_rva": 37168, "resume_rva": 11063}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 26]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe6ffff`
native_hex: `0fc8894614e92d80ffff`

## Record 1638

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11090, "guard_rva": 43792, "native_rva": 43920, "fallback_rva": 37200, "resume_rva": 11095}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 27]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfe5ffff`
native_hex: `0fc8894618e9bd7fffff`

## Record 1639

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11104, "guard_rva": 43936, "native_rva": 44064, "fallback_rva": 37232, "resume_rva": 11110}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 28]`.

original_span: `0fc8834dfcff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fe5ffff`
native_hex: `0fc8834dfcffe93b7fffff`

## Record 1640

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11327, "guard_rva": 44080, "native_rva": 44208, "fallback_rva": 37264, "resume_rva": 11334}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 29]`.

original_span: `0fc889068b4604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffe4ffff`
native_hex: `0fc889068b4604e98a7fffff`

## Record 1641

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11340, "guard_rva": 44224, "native_rva": 44352, "fallback_rva": 37296, "resume_rva": 11345}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 30]`.

original_span: `0fc8894604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fe4ffff`
native_hex: `0fc8894604e9077fffff`

## Record 1642

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11354, "guard_rva": 44368, "native_rva": 44496, "fallback_rva": 37328, "resume_rva": 11359}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 31]`.

original_span: `0fc8894608`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fe4ffff`
native_hex: `0fc8894608e9857effff`

## Record 1643

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11368, "guard_rva": 44512, "native_rva": 44640, "fallback_rva": 37360, "resume_rva": 11373}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 32]`.

original_span: `0fc889460c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe3ffff`
native_hex: `0fc889460ce9037effff`

## Record 1644

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11382, "guard_rva": 44656, "native_rva": 44784, "fallback_rva": 37392, "resume_rva": 11387}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 33]`.

original_span: `0fc8894610`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe3ffff`
native_hex: `0fc8894610e9817dffff`

## Record 1645

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11396, "guard_rva": 44800, "native_rva": 44928, "fallback_rva": 37424, "resume_rva": 11401}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 34]`.

original_span: `0fc8894614`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe2ffff`
native_hex: `0fc8894614e9ff7cffff`

## Record 1646

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11428, "guard_rva": 44944, "native_rva": 45072, "fallback_rva": 37456, "resume_rva": 11433}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 35]`.

original_span: `0fc8894618`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe2ffff`
native_hex: `0fc8894618e98f7cffff`

## Record 1647

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11442, "guard_rva": 45088, "native_rva": 45216, "fallback_rva": 37488, "resume_rva": 11447}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 36]`.

original_span: `0fc889461c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe1ffff`
native_hex: `0fc889461ce90d7cffff`

## Record 1648

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11795, "guard_rva": 45232, "native_rva": 45360, "fallback_rva": 37520, "resume_rva": 11802}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 37]`.

original_span: `0fc889078b4704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe1ffff`
native_hex: `0fc889078b4704e9de7cffff`

## Record 1649

R2 — sbp2port.sys. Addresses: `{"entry_rva": 11808, "guard_rva": 45376, "native_rva": 45504, "fallback_rva": 37552, "resume_rva": 11814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 38]`.

original_span: `0fc857894704`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe1ffff`
native_hex: `0fc857894704e95b7cffff`

## Record 1650

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12689, "guard_rva": 45520, "native_rva": 45648, "fallback_rva": 37584, "resume_rva": 12697}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 39]`.

original_span: `0fc88d969c010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe0ffff`
native_hex: `0fc88d969c010000e93c7fffff`

## Record 1651

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12707, "guard_rva": 45664, "native_rva": 45792, "fallback_rva": 37616, "resume_rva": 12717}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 40]`.

original_span: `0fc889028b8638010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe0ffff`
native_hex: `0fc889028b8638010000e9be7effff`

## Record 1652

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12729, "guard_rva": 45808, "native_rva": 45936, "fallback_rva": 37648, "resume_rva": 12734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 41]`.

original_span: `0fc8518902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdfffff`
native_hex: `0fc8518902e9447effff`

## Record 1653

R2 — sbp2port.sys. Addresses: `{"entry_rva": 12976, "guard_rva": 45952, "native_rva": 46080, "fallback_rva": 37680, "resume_rva": 12984}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 42]`.

original_span: `0fc8890166833901`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdfffff`
native_hex: `0fc8890166833901e9ab7effff`

## Record 1654

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13014, "guard_rva": 46096, "native_rva": 46224, "fallback_rva": 37712, "resume_rva": 13021}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 43]`.

original_span: `0fc88901668b01`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdeffff`
native_hex: `0fc88901668b01e9417effff`

## Record 1655

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13228, "guard_rva": 46240, "native_rva": 46368, "fallback_rva": 37744, "resume_rva": 13238}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 44]`.

original_span: `0fc889018b8654020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdeffff`
native_hex: `0fc889018b8654020000e9877effff`

## Record 1656

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13244, "guard_rva": 46384, "native_rva": 46512, "fallback_rva": 37776, "resume_rva": 13252}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 45]`.

original_span: `0fc8898654020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffddffff`
native_hex: `0fc8898654020000e9077effff`

## Record 1657

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13264, "guard_rva": 46528, "native_rva": 46656, "fallback_rva": 37808, "resume_rva": 13273}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 46]`.

original_span: `0fc8668b8e54020000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fddffff`
native_hex: `0fc8668b8e54020000e98b7dffff`

## Record 1658

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13543, "guard_rva": 46672, "native_rva": 46800, "fallback_rva": 37840, "resume_rva": 13551}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 47]`.

original_span: `0fc88d96e4010000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fddffff`
native_hex: `0fc88d96e4010000e9127effff`

## Record 1659

R2 — sbp2port.sys. Addresses: `{"entry_rva": 13561, "guard_rva": 46816, "native_rva": 46944, "fallback_rva": 37872, "resume_rva": 13566}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 48]`.

original_span: `0fc8518902`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afdcffff`
native_hex: `0fc8518902e9947dffff`

## Record 1660

R2 — sbp2port.sys. Addresses: `{"entry_rva": 14958, "guard_rva": 46960, "native_rva": 47088, "fallback_rva": 37904, "resume_rva": 14963}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 49]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fdcffff`
native_hex: `0fc88b4dfce97982ffff`

## Record 1661

R2 — sbp2port.sys. Addresses: `{"entry_rva": 14978, "guard_rva": 47104, "native_rva": 47232, "fallback_rva": 37936, "resume_rva": 14983}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 50]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdbffff`
native_hex: `0fc88b4dfce9fd81ffff`

## Record 1662

R2 — sbp2port.sys. Addresses: `{"entry_rva": 15504, "guard_rva": 47248, "native_rva": 47376, "fallback_rva": 37968, "resume_rva": 15509}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 51]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdbffff`
native_hex: `0fc88b4dfce97b83ffff`

## Record 1663

R2 — sbp2port.sys. Addresses: `{"entry_rva": 15524, "guard_rva": 47392, "native_rva": 47520, "fallback_rva": 38000, "resume_rva": 15529}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 52]`.

original_span: `0fc88b4dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efdaffff`
native_hex: `0fc88b4dfce9ff82ffff`

## Record 1664

R2 — sbp2port.sys. Addresses: `{"entry_rva": 18817, "guard_rva": 47536, "native_rva": 47664, "fallback_rva": 38032, "resume_rva": 18825}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 53]`.

original_span: `0fc8668179020001`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fdaffff`
native_hex: `0fc8668179020001e94c8fffff`

## Record 1665

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22535, "guard_rva": 47680, "native_rva": 47808, "fallback_rva": 38064, "resume_rva": 22540}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 54]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fdaffff`
native_hex: `0fc88b4a1ce9429dffff`

## Record 1666

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22555, "guard_rva": 47824, "native_rva": 47952, "fallback_rva": 38096, "resume_rva": 22560}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 55]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd9ffff`
native_hex: `0fc88b4a1ce9c69cffff`

## Record 1667

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22598, "guard_rva": 47968, "native_rva": 48096, "fallback_rva": 38128, "resume_rva": 22603}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 56]`.

original_span: `0fc88b7238`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd9ffff`
native_hex: `0fc88b7238e9619cffff`

## Record 1668

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22619, "guard_rva": 48112, "native_rva": 48240, "fallback_rva": 38160, "resume_rva": 22624}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 57]`.

original_span: `0fc88b7238`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd8ffff`
native_hex: `0fc88b7238e9e69bffff`

## Record 1669

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22736, "guard_rva": 48256, "native_rva": 48384, "fallback_rva": 38192, "resume_rva": 22741}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 58]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd8ffff`
native_hex: `0fc88b4a1ce9cb9bffff`

## Record 1670

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22756, "guard_rva": 48400, "native_rva": 48528, "fallback_rva": 38224, "resume_rva": 22761}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 59]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd7ffff`
native_hex: `0fc88b4a1ce94f9bffff`

## Record 1671

R2 — sbp2port.sys. Addresses: `{"entry_rva": 22927, "guard_rva": 48544, "native_rva": 48672, "fallback_rva": 38256, "resume_rva": 22932}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 60]`.

original_span: `0fc88b4a1c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd7ffff`
native_hex: `0fc88b4a1ce96a9bffff`

## Record 1672

R2 — sbp2port.sys. Addresses: `{"entry_rva": 23104, "guard_rva": 48688, "native_rva": 48816, "fallback_rva": 38288, "resume_rva": 23109}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 61]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffd6ffff`
native_hex: `0fc88945f8e98b9bffff`

## Record 1673

R2 — sbp2port.sys. Addresses: `{"entry_rva": 23176, "guard_rva": 48832, "native_rva": 48960, "fallback_rva": 38320, "resume_rva": 23181}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 62]`.

original_span: `0fc88945f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fd6ffff`
native_hex: `0fc88945f8e9439bffff`

## Record 1674

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28460, "guard_rva": 48976, "native_rva": 49104, "fallback_rva": 38352, "resume_rva": 28467}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 63]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fd6ffff`
native_hex: `0fc8a900000080e957afffff`

## Record 1675

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28481, "guard_rva": 49120, "native_rva": 49248, "fallback_rva": 38384, "resume_rva": 28488}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 64]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd5ffff`
native_hex: `0fc88bc88b431ce9dcaeffff`

## Record 1676

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28494, "guard_rva": 49264, "native_rva": 49392, "fallback_rva": 38416, "resume_rva": 28499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 65]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fd5ffff`
native_hex: `0fc8ff7510e959aeffff`

## Record 1677

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28587, "guard_rva": 49408, "native_rva": 49536, "fallback_rva": 38448, "resume_rva": 28594}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 66]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfd4ffff`
native_hex: `0fc88bc88b431ce926aeffff`

## Record 1678

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28600, "guard_rva": 49552, "native_rva": 49680, "fallback_rva": 38480, "resume_rva": 28605}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 67]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fd4ffff`
native_hex: `0fc8ff7510e9a3adffff`

## Record 1679

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28655, "guard_rva": 49696, "native_rva": 49824, "fallback_rva": 38512, "resume_rva": 28662}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 68]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efd3ffff`
native_hex: `0fc88bc88b431ce94aadffff`

## Record 1680

R2 — sbp2port.sys. Addresses: `{"entry_rva": 28668, "guard_rva": 49840, "native_rva": 49968, "fallback_rva": 38544, "resume_rva": 28673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 69]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fd3ffff`
native_hex: `0fc8ff7510e9c7acffff`

## Record 1681

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29067, "guard_rva": 49984, "native_rva": 50112, "fallback_rva": 38576, "resume_rva": 29074}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 70]`.

original_span: `0fc88bc88b431c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fd3ffff`
native_hex: `0fc88bc88b431ce9c6adffff`

## Record 1682

R2 — sbp2port.sys. Addresses: `{"entry_rva": 29080, "guard_rva": 50128, "native_rva": 50256, "fallback_rva": 38608, "resume_rva": 29085}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 71]`.

original_span: `0fc8ff7510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fd2ffff`
native_hex: `0fc8ff7510e943adffff`

## Record 1683

R2 — sbp2port.sys. Addresses: `{"entry_rva": 30668, "guard_rva": 50272, "native_rva": 50400, "fallback_rva": 38640, "resume_rva": 30675}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 72]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fd2ffff`
native_hex: `0fc8a900000080e9e7b2ffff`

## Record 1684

R2 — sbp2port.sys. Addresses: `{"entry_rva": 30969, "guard_rva": 50416, "native_rva": 50544, "fallback_rva": 38672, "resume_rva": 30976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 73]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfd1ffff`
native_hex: `0fc8a900000080e984b3ffff`

## Record 1685

R2 — sbp2port.sys. Addresses: `{"entry_rva": 31194, "guard_rva": 50560, "native_rva": 50688, "fallback_rva": 38704, "resume_rva": 31201}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 74]`.

original_span: `0fc88bd08b4114`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fd1ffff`
native_hex: `0fc88bd08b4114e9d5b3ffff`

## Record 1686

R2 — sbp2port.sys. Addresses: `{"entry_rva": 31213, "guard_rva": 50704, "native_rva": 50832, "fallback_rva": 38736, "resume_rva": 31220}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 75]`.

original_span: `0fc852508d45b8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfd0ffff`
native_hex: `0fc852508d45b8e958b3ffff`

## Record 1687

R2 — sbp2port.sys. Addresses: `{"entry_rva": 31534, "guard_rva": 50848, "native_rva": 50976, "fallback_rva": 38768, "resume_rva": 31541}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "sites", 76]`.

original_span: `0fc8a900000080`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fd0ffff`
native_hex: `0fc8a900000080e909b4ffff`

## Record 1688

R2 — sbp2port.sys. Addresses: `{"rva": 8289}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 0]`.

original_span: `0fc8c1e002`
fallback_hex: `9c86e0c1c01086e09dc1e002e96592ffff`

## Record 1689

R2 — sbp2port.sys. Addresses: `{"rva": 8320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 1]`.

original_span: `0fc8ff45f4`
fallback_hex: `9c86e0c1c01086e09dff45f4e96492ffff`

## Record 1690

R2 — sbp2port.sys. Addresses: `{"rva": 8342}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 2]`.

original_span: `0fc8ff45f4`
fallback_hex: `9c86e0c1c01086e09dff45f4e95a92ffff`

## Record 1691

R2 — sbp2port.sys. Addresses: `{"rva": 8364}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 3]`.

original_span: `0fc823c63d00b8a000`
fallback_hex: `9c86e0c1c01086e09d23c63d00b8a000e95092ffff`

## Record 1692

R2 — sbp2port.sys. Addresses: `{"rva": 8399}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 4]`.

original_span: `0fc8894104`
fallback_hex: `9c86e0c1c01086e09d894104e95392ffff`

## Record 1693

R2 — sbp2port.sys. Addresses: `{"rva": 8568}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 5]`.

original_span: `0fc8894104`
fallback_hex: `9c86e0c1c01086e09d894104e9dc92ffff`

## Record 1694

R2 — sbp2port.sys. Addresses: `{"rva": 8675}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 6]`.

original_span: `0fc8ff45f4`
fallback_hex: `9c86e0c1c01086e09dff45f4e92793ffff`

## Record 1695

R2 — sbp2port.sys. Addresses: `{"rva": 8734}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 7]`.

original_span: `0fc88b4de8`
fallback_hex: `9c86e0c1c01086e09d8b4de8e94293ffff`

## Record 1696

R2 — sbp2port.sys. Addresses: `{"rva": 8804}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 8]`.

original_span: `0fc88b4dd0`
fallback_hex: `9c86e0c1c01086e09d8b4dd0e96893ffff`

## Record 1697

R2 — sbp2port.sys. Addresses: `{"rva": 8990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 9]`.

original_span: `0fc890c1e810`
fallback_hex: `9c86e0c1c01086e09d90c1e810e90294ffff`

## Record 1698

R2 — sbp2port.sys. Addresses: `{"rva": 9214}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 10]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9c294ffff`

## Record 1699

R2 — sbp2port.sys. Addresses: `{"rva": 9287}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 11]`.

original_span: `0fc8ff45f4`
fallback_hex: `9c86e0c1c01086e09dff45f4e9eb94ffff`

## Record 1700

R2 — sbp2port.sys. Addresses: `{"rva": 9315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 12]`.

original_span: `0fc88b4de8`
fallback_hex: `9c86e0c1c01086e09d8b4de8e9e794ffff`

## Record 1701

R2 — sbp2port.sys. Addresses: `{"rva": 9584}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 13]`.

original_span: `0fc88b7d0c`
fallback_hex: `9c86e0c1c01086e09d8b7d0ce9d495ffff`

## Record 1702

R2 — sbp2port.sys. Addresses: `{"rva": 9629}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 14]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9e195ffff`

## Record 1703

R2 — sbp2port.sys. Addresses: `{"rva": 9962}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 15]`.

original_span: `0fc88b0ec1e810`
fallback_hex: `9c86e0c1c01086e09d8b0ec1e810e90e97ffff`

## Record 1704

R2 — sbp2port.sys. Addresses: `{"rva": 10554}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 16]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce93e99ffff`

## Record 1705

R2 — sbp2port.sys. Addresses: `{"rva": 10574}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 17]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce93299ffff`

## Record 1706

R2 — sbp2port.sys. Addresses: `{"rva": 10608}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 18]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce93499ffff`

## Record 1707

R2 — sbp2port.sys. Addresses: `{"rva": 10628}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 19]`.

original_span: `0fc88b511c`
fallback_hex: `9c86e0c1c01086e09d8b511ce92899ffff`

## Record 1708

R2 — sbp2port.sys. Addresses: `{"rva": 10784}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 20]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e9a499ffff`

## Record 1709

R2 — sbp2port.sys. Addresses: `{"rva": 10816}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 21]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e9a499ffff`

## Record 1710

R2 — sbp2port.sys. Addresses: `{"rva": 10830}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 22]`.

original_span: `0fc889461c`
fallback_hex: `9c86e0c1c01086e09d89461ce99299ffff`

## Record 1711

R2 — sbp2port.sys. Addresses: `{"rva": 11016}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 23]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e92c9affff`

## Record 1712

R2 — sbp2port.sys. Addresses: `{"rva": 11030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 24]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce91a9affff`

## Record 1713

R2 — sbp2port.sys. Addresses: `{"rva": 11044}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 25]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e9089affff`

## Record 1714

R2 — sbp2port.sys. Addresses: `{"rva": 11058}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 26]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e9f699ffff`

## Record 1715

R2 — sbp2port.sys. Addresses: `{"rva": 11090}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 27]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e9f699ffff`

## Record 1716

R2 — sbp2port.sys. Addresses: `{"rva": 11104}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 28]`.

original_span: `0fc8834dfcff`
fallback_hex: `9c86e0c1c01086e09d834dfcffe9e499ffff`

## Record 1717

R2 — sbp2port.sys. Addresses: `{"rva": 11327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 29]`.

original_span: `0fc889068b4604`
fallback_hex: `9c86e0c1c01086e09d89068b4604e9a39affff`

## Record 1718

R2 — sbp2port.sys. Addresses: `{"rva": 11340}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 30]`.

original_span: `0fc8894604`
fallback_hex: `9c86e0c1c01086e09d894604e9909affff`

## Record 1719

R2 — sbp2port.sys. Addresses: `{"rva": 11354}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 31]`.

original_span: `0fc8894608`
fallback_hex: `9c86e0c1c01086e09d894608e97e9affff`

## Record 1720

R2 — sbp2port.sys. Addresses: `{"rva": 11368}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 32]`.

original_span: `0fc889460c`
fallback_hex: `9c86e0c1c01086e09d89460ce96c9affff`

## Record 1721

R2 — sbp2port.sys. Addresses: `{"rva": 11382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 33]`.

original_span: `0fc8894610`
fallback_hex: `9c86e0c1c01086e09d894610e95a9affff`

## Record 1722

R2 — sbp2port.sys. Addresses: `{"rva": 11396}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 34]`.

original_span: `0fc8894614`
fallback_hex: `9c86e0c1c01086e09d894614e9489affff`

## Record 1723

R2 — sbp2port.sys. Addresses: `{"rva": 11428}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 35]`.

original_span: `0fc8894618`
fallback_hex: `9c86e0c1c01086e09d894618e9489affff`

## Record 1724

R2 — sbp2port.sys. Addresses: `{"rva": 11442}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 36]`.

original_span: `0fc889461c`
fallback_hex: `9c86e0c1c01086e09d89461ce9369affff`

## Record 1725

R2 — sbp2port.sys. Addresses: `{"rva": 11795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 37]`.

original_span: `0fc889078b4704`
fallback_hex: `9c86e0c1c01086e09d89078b4704e9779bffff`

## Record 1726

R2 — sbp2port.sys. Addresses: `{"rva": 11808}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 38]`.

original_span: `0fc857894704`
fallback_hex: `9c86e0c1c01086e09d57894704e9649bffff`

## Record 1727

R2 — sbp2port.sys. Addresses: `{"rva": 12689}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 39]`.

original_span: `0fc88d969c010000`
fallback_hex: `9c86e0c1c01086e09d8d969c010000e9b59effff`

## Record 1728

R2 — sbp2port.sys. Addresses: `{"rva": 12707}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 40]`.

original_span: `0fc889028b8638010000`
fallback_hex: `9c86e0c1c01086e09d89028b8638010000e9a79effff`

## Record 1729

R2 — sbp2port.sys. Addresses: `{"rva": 12729}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 41]`.

original_span: `0fc8518902`
fallback_hex: `9c86e0c1c01086e09d518902e99d9effff`

## Record 1730

R2 — sbp2port.sys. Addresses: `{"rva": 12976}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 42]`.

original_span: `0fc8890166833901`
fallback_hex: `9c86e0c1c01086e09d890166833901e9749fffff`

## Record 1731

R2 — sbp2port.sys. Addresses: `{"rva": 13014}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 43]`.

original_span: `0fc88901668b01`
fallback_hex: `9c86e0c1c01086e09d8901668b01e97a9fffff`

## Record 1732

R2 — sbp2port.sys. Addresses: `{"rva": 13228}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 44]`.

original_span: `0fc889018b8654020000`
fallback_hex: `9c86e0c1c01086e09d89018b8654020000e930a0ffff`

## Record 1733

R2 — sbp2port.sys. Addresses: `{"rva": 13244}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 45]`.

original_span: `0fc8898654020000`
fallback_hex: `9c86e0c1c01086e09d898654020000e920a0ffff`

## Record 1734

R2 — sbp2port.sys. Addresses: `{"rva": 13264}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 46]`.

original_span: `0fc8668b8e54020000`
fallback_hex: `9c86e0c1c01086e09d668b8e54020000e914a0ffff`

## Record 1735

R2 — sbp2port.sys. Addresses: `{"rva": 13543}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 47]`.

original_span: `0fc88d96e4010000`
fallback_hex: `9c86e0c1c01086e09d8d96e4010000e90ba1ffff`

## Record 1736

R2 — sbp2port.sys. Addresses: `{"rva": 13561}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 48]`.

original_span: `0fc8518902`
fallback_hex: `9c86e0c1c01086e09d518902e9fda0ffff`

## Record 1737

R2 — sbp2port.sys. Addresses: `{"rva": 14958}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 49]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce952a6ffff`

## Record 1738

R2 — sbp2port.sys. Addresses: `{"rva": 14978}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 50]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce946a6ffff`

## Record 1739

R2 — sbp2port.sys. Addresses: `{"rva": 15504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 51]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce934a8ffff`

## Record 1740

R2 — sbp2port.sys. Addresses: `{"rva": 15524}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 52]`.

original_span: `0fc88b4dfc`
fallback_hex: `9c86e0c1c01086e09d8b4dfce928a8ffff`

## Record 1741

R2 — sbp2port.sys. Addresses: `{"rva": 18817}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 53]`.

original_span: `0fc8668179020001`
fallback_hex: `9c86e0c1c01086e09d668179020001e9e5b4ffff`

## Record 1742

R2 — sbp2port.sys. Addresses: `{"rva": 22535}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 54]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce94bc3ffff`

## Record 1743

R2 — sbp2port.sys. Addresses: `{"rva": 22555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 55]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce93fc3ffff`

## Record 1744

R2 — sbp2port.sys. Addresses: `{"rva": 22598}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 56]`.

original_span: `0fc88b7238`
fallback_hex: `9c86e0c1c01086e09d8b7238e94ac3ffff`

## Record 1745

R2 — sbp2port.sys. Addresses: `{"rva": 22619}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 57]`.

original_span: `0fc88b7238`
fallback_hex: `9c86e0c1c01086e09d8b7238e93fc3ffff`

## Record 1746

R2 — sbp2port.sys. Addresses: `{"rva": 22736}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 58]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce994c3ffff`

## Record 1747

R2 — sbp2port.sys. Addresses: `{"rva": 22756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 59]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce988c3ffff`

## Record 1748

R2 — sbp2port.sys. Addresses: `{"rva": 22927}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 60]`.

original_span: `0fc88b4a1c`
fallback_hex: `9c86e0c1c01086e09d8b4a1ce913c4ffff`

## Record 1749

R2 — sbp2port.sys. Addresses: `{"rva": 23104}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 61]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e9a4c4ffff`

## Record 1750

R2 — sbp2port.sys. Addresses: `{"rva": 23176}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 62]`.

original_span: `0fc88945f8`
fallback_hex: `9c86e0c1c01086e09d8945f8e9ccc4ffff`

## Record 1751

R2 — sbp2port.sys. Addresses: `{"rva": 28460}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 63]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e950d9ffff`

## Record 1752

R2 — sbp2port.sys. Addresses: `{"rva": 28481}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 64]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce945d9ffff`

## Record 1753

R2 — sbp2port.sys. Addresses: `{"rva": 28494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 65]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e932d9ffff`

## Record 1754

R2 — sbp2port.sys. Addresses: `{"rva": 28587}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 66]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce96fd9ffff`

## Record 1755

R2 — sbp2port.sys. Addresses: `{"rva": 28600}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 67]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e95cd9ffff`

## Record 1756

R2 — sbp2port.sys. Addresses: `{"rva": 28655}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 68]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce973d9ffff`

## Record 1757

R2 — sbp2port.sys. Addresses: `{"rva": 28668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 69]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e960d9ffff`

## Record 1758

R2 — sbp2port.sys. Addresses: `{"rva": 29067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 70]`.

original_span: `0fc88bc88b431c`
fallback_hex: `9c86e0c1c01086e09d8bc88b431ce9cfdaffff`

## Record 1759

R2 — sbp2port.sys. Addresses: `{"rva": 29080}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 71]`.

original_span: `0fc8ff7510`
fallback_hex: `9c86e0c1c01086e09dff7510e9bcdaffff`

## Record 1760

R2 — sbp2port.sys. Addresses: `{"rva": 30668}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 72]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9d0e0ffff`

## Record 1761

R2 — sbp2port.sys. Addresses: `{"rva": 30969}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 73]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9dde1ffff`

## Record 1762

R2 — sbp2port.sys. Addresses: `{"rva": 31194}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 74]`.

original_span: `0fc88bd08b4114`
fallback_hex: `9c86e0c1c01086e09d8bd08b4114e99ee2ffff`

## Record 1763

R2 — sbp2port.sys. Addresses: `{"rva": 31213}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 75]`.

original_span: `0fc852508d45b8`
fallback_hex: `9c86e0c1c01086e09d52508d45b8e991e2ffff`

## Record 1764

R2 — sbp2port.sys. Addresses: `{"rva": 31534}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[31, "new_changes", 76]`.

original_span: `0fc8a900000080`
fallback_hex: `9c86e0c1c01086e09da900000080e9b2e3ffff`

## Record 1765

R2 — 61883.sys. Addresses: `{"entry_rva": 5978, "guard_rva": 27104, "native_rva": 27232, "fallback_rva": 26096, "resume_rva": 5983}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 0]`.

original_span: `0fc88b7d18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9affbffff`
native_hex: `0fc88b7d18e9f5acffff`

## Record 1766

R2 — 61883.sys. Addresses: `{"entry_rva": 5993, "guard_rva": 27248, "native_rva": 27376, "fallback_rva": 26128, "resume_rva": 6000}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 1]`.

original_span: `0fc889078b4510`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ffbffff`
native_hex: `0fc889078b4510e974acffff`

## Record 1767

R2 — 61883.sys. Addresses: `{"entry_rva": 6062, "guard_rva": 27392, "native_rva": 27520, "fallback_rva": 26160, "resume_rva": 6068}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 2]`.

original_span: `0fc889068b07`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cffaffff`
native_hex: `0fc889068b07e929acffff`

## Record 1768

R2 — 61883.sys. Addresses: `{"entry_rva": 6074, "guard_rva": 27536, "native_rva": 27664, "fallback_rva": 26192, "resume_rva": 6079}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 3]`.

original_span: `0fc889075f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ffaffff`
native_hex: `0fc889075fe9a5abffff`

## Record 1769

R2 — 61883.sys. Addresses: `{"entry_rva": 9507, "guard_rva": 27680, "native_rva": 27808, "fallback_rva": 26224, "resume_rva": 9517}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 4]`.

original_span: `0fc88bc88b86a8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff9ffff`
native_hex: `0fc88bc88b86a8000000e97eb8ffff`

## Record 1770

R2 — 61883.sys. Addresses: `{"entry_rva": 9525, "guard_rva": 27824, "native_rva": 27952, "fallback_rva": 26256, "resume_rva": 9530}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 5]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff9ffff`
native_hex: `0fc8c1e810e900b8ffff`

## Record 1771

R2 — 61883.sys. Addresses: `{"entry_rva": 9671, "guard_rva": 27968, "native_rva": 28096, "fallback_rva": 26288, "resume_rva": 9681}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 6]`.

original_span: `0fc88bc88b86ac000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff9ffff`
native_hex: `0fc88bc88b86ac000000e902b8ffff`

## Record 1772

R2 — 61883.sys. Addresses: `{"entry_rva": 9689, "guard_rva": 28112, "native_rva": 28240, "fallback_rva": 26320, "resume_rva": 9694}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "sites", 7]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff8ffff`
native_hex: `0fc8c1e810e984b7ffff`

## Record 1773

R2 — 61883.sys. Addresses: `{"rva": 5978}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 0]`.

original_span: `0fc88b7d18`
fallback_hex: `9c86e0c1c01086e09d8b7d18e95eb1ffff`

## Record 1774

R2 — 61883.sys. Addresses: `{"rva": 5993}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 1]`.

original_span: `0fc889078b4510`
fallback_hex: `9c86e0c1c01086e09d89078b4510e94db1ffff`

## Record 1775

R2 — 61883.sys. Addresses: `{"rva": 6062}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 2]`.

original_span: `0fc889068b07`
fallback_hex: `9c86e0c1c01086e09d89068b07e972b1ffff`

## Record 1776

R2 — 61883.sys. Addresses: `{"rva": 6074}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 3]`.

original_span: `0fc889075f`
fallback_hex: `9c86e0c1c01086e09d89075fe95eb1ffff`

## Record 1777

R2 — 61883.sys. Addresses: `{"rva": 9507}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 4]`.

original_span: `0fc88bc88b86a8000000`
fallback_hex: `9c86e0c1c01086e09d8bc88b86a8000000e9a7beffff`

## Record 1778

R2 — 61883.sys. Addresses: `{"rva": 9525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 5]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e999beffff`

## Record 1779

R2 — 61883.sys. Addresses: `{"rva": 9671}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 6]`.

original_span: `0fc88bc88b86ac000000`
fallback_hex: `9c86e0c1c01086e09d8bc88b86ac000000e90bbfffff`

## Record 1780

R2 — 61883.sys. Addresses: `{"rva": 9689}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[32, "new_changes", 7]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9fdbeffff`

## Record 1781

R2 — sonydcam.sys. Addresses: `{"entry_rva": 1068, "guard_rva": 23008, "native_rva": 23136, "fallback_rva": 22256, "resume_rva": 1073}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[33, "sites", 0]`.

original_span: `0fc88b7dfc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9affcffff`
native_hex: `0fc88b7dfce9c7a9ffff`

## Record 1782

R2 — sonydcam.sys. Addresses: `{"rva": 1068}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[33, "new_changes", 0]`.

original_span: `0fc88b7dfc`
fallback_hex: `9c86e0c1c01086e09d8b7dfce930adffff`

## Record 1783

R2 — pca200e.sys. Addresses: `{"entry_rva": 8712, "guard_rva": 32576, "native_rva": 32704, "fallback_rva": 31392, "resume_rva": 8720}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 0]`.

original_span: `0fc88986bc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9fffaffff`
native_hex: `0fc88986bc000000e943a2ffff`

## Record 1784

R2 — pca200e.sys. Addresses: `{"entry_rva": 8732, "guard_rva": 32720, "native_rva": 32848, "fallback_rva": 31424, "resume_rva": 8740}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 1]`.

original_span: `0fc88986c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98ffaffff`
native_hex: `0fc88986c8000000e9c7a1ffff`

## Record 1785

R2 — pca200e.sys. Addresses: `{"entry_rva": 8749, "guard_rva": 32864, "native_rva": 32992, "fallback_rva": 31456, "resume_rva": 8756}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 2]`.

original_span: `0fc88bf88b413c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91ffaffff`
native_hex: `0fc88bf88b413ce948a1ffff`

## Record 1786

R2 — pca200e.sys. Addresses: `{"entry_rva": 8762, "guard_rva": 33008, "native_rva": 33136, "fallback_rva": 31488, "resume_rva": 8769}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 3]`.

original_span: `0fc88bd88b4140`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff9ffff`
native_hex: `0fc88bd88b4140e9c5a0ffff`

## Record 1787

R2 — pca200e.sys. Addresses: `{"entry_rva": 8775, "guard_rva": 33152, "native_rva": 33280, "fallback_rva": 31520, "resume_rva": 8782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 4]`.

original_span: `0fc88bd08b4144`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff9ffff`
native_hex: `0fc88bd08b4144e942a0ffff`

## Record 1788

R2 — pca200e.sys. Addresses: `{"entry_rva": 8788, "guard_rva": 33296, "native_rva": 33424, "fallback_rva": 31552, "resume_rva": 8794}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 5]`.

original_span: `0fc803fb03f8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cff8ffff`
native_hex: `0fc803fb03f8e9bf9fffff`

## Record 1789

R2 — pca200e.sys. Addresses: `{"entry_rva": 8814, "guard_rva": 33440, "native_rva": 33568, "fallback_rva": 31584, "resume_rva": 8819}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 6]`.

original_span: `0fc88945fc`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95ff8ffff`
native_hex: `0fc88945fce9499fffff`

## Record 1790

R2 — pca200e.sys. Addresses: `{"entry_rva": 8831, "guard_rva": 33584, "native_rva": 33712, "fallback_rva": 31616, "resume_rva": 8841}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 7]`.

original_span: `0fc88bd08b81c8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9eff7ffff`
native_hex: `0fc88bd08b81c8000000e9ca9effff`

## Record 1791

R2 — pca200e.sys. Addresses: `{"entry_rva": 8847, "guard_rva": 33728, "native_rva": 33856, "fallback_rva": 31648, "resume_rva": 8857}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 8]`.

original_span: `0fc88bf88b81cc000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97ff7ffff`
native_hex: `0fc88bf88b81cc000000e94a9effff`

## Record 1792

R2 — pca200e.sys. Addresses: `{"entry_rva": 8863, "guard_rva": 33872, "native_rva": 34000, "fallback_rva": 31680, "resume_rva": 8873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 9]`.

original_span: `0fc88bd88b81d0000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90ff7ffff`
native_hex: `0fc88bd88b81d0000000e9ca9dffff`

## Record 1793

R2 — pca200e.sys. Addresses: `{"entry_rva": 8879, "guard_rva": 34016, "native_rva": 34144, "fallback_rva": 31712, "resume_rva": 8887}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "sites", 10]`.

original_span: `0fc88b8ed8000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99ff6ffff`
native_hex: `0fc88b8ed8000000e94a9dffff`

## Record 1794

R2 — pca200e.sys. Addresses: `{"rva": 8712}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 0]`.

original_span: `0fc88986bc000000`
fallback_hex: `9c86e0c1c01086e09d8986bc000000e95ca7ffff`

## Record 1795

R2 — pca200e.sys. Addresses: `{"rva": 8732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 1]`.

original_span: `0fc88986c8000000`
fallback_hex: `9c86e0c1c01086e09d8986c8000000e950a7ffff`

## Record 1796

R2 — pca200e.sys. Addresses: `{"rva": 8749}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 2]`.

original_span: `0fc88bf88b413c`
fallback_hex: `9c86e0c1c01086e09d8bf88b413ce941a7ffff`

## Record 1797

R2 — pca200e.sys. Addresses: `{"rva": 8762}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 3]`.

original_span: `0fc88bd88b4140`
fallback_hex: `9c86e0c1c01086e09d8bd88b4140e92ea7ffff`

## Record 1798

R2 — pca200e.sys. Addresses: `{"rva": 8775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 4]`.

original_span: `0fc88bd08b4144`
fallback_hex: `9c86e0c1c01086e09d8bd08b4144e91ba7ffff`

## Record 1799

R2 — pca200e.sys. Addresses: `{"rva": 8788}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 5]`.

original_span: `0fc803fb03f8`
fallback_hex: `9c86e0c1c01086e09d03fb03f8e908a7ffff`

## Record 1800

R2 — pca200e.sys. Addresses: `{"rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 6]`.

original_span: `0fc88945fc`
fallback_hex: `9c86e0c1c01086e09d8945fce902a7ffff`

## Record 1801

R2 — pca200e.sys. Addresses: `{"rva": 8831}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 7]`.

original_span: `0fc88bd08b81c8000000`
fallback_hex: `9c86e0c1c01086e09d8bd08b81c8000000e9f3a6ffff`

## Record 1802

R2 — pca200e.sys. Addresses: `{"rva": 8847}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 8]`.

original_span: `0fc88bf88b81cc000000`
fallback_hex: `9c86e0c1c01086e09d8bf88b81cc000000e9e3a6ffff`

## Record 1803

R2 — pca200e.sys. Addresses: `{"rva": 8863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 9]`.

original_span: `0fc88bd88b81d0000000`
fallback_hex: `9c86e0c1c01086e09d8bd88b81d0000000e9d3a6ffff`

## Record 1804

R2 — pca200e.sys. Addresses: `{"rva": 8879}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[34, "new_changes", 10]`.

original_span: `0fc88b8ed8000000`
fallback_hex: `9c86e0c1c01086e09d8b8ed8000000e9c3a6ffff`

## Record 1805

R2 — ddraw.dll. Addresses: `{"entry_rva": 59817, "guard_rva": 376832, "native_rva": 376960, "fallback_rva": 360448, "resume_rva": 59822}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[35, "sites", 0]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fbfffff`
native_hex: `0fca83c604e92429fbff`

## Record 1806

R2 — ddraw.dll. Addresses: `{"entry_rva": 59853, "guard_rva": 376976, "native_rva": 377104, "fallback_rva": 360480, "resume_rva": 59858}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[35, "sites", 1]`.

original_span: `0fca83c604`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fbfffff`
native_hex: `0fca83c604e9b828fbff`

## Record 1807

R2 — ddraw.dll. Addresses: `{"rva": 59817}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[35, "new_changes", 0]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e99d69fbff`

## Record 1808

R2 — ddraw.dll. Addresses: `{"rva": 59853}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[35, "new_changes", 1]`.

original_span: `0fca83c604`
fallback_hex: `9c86f2c1c21086f29d83c604e9a169fbff`

## Record 1809

R2 — qdv.dll. Addresses: `{"entry_rva": 67856, "guard_rva": 233472, "native_rva": 233600, "fallback_rva": 225552, "resume_rva": 67861}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 0]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe0ffff`
native_hex: `0fc8c1e810e98b78fdff`

## Record 1810

R2 — qdv.dll. Addresses: `{"entry_rva": 68002, "guard_rva": 233616, "native_rva": 233744, "fallback_rva": 225584, "resume_rva": 68007}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 1]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe0ffff`
native_hex: `0fc80f6ec8e98d78fdff`

## Record 1811

R2 — qdv.dll. Addresses: `{"entry_rva": 94828, "guard_rva": 233760, "native_rva": 233888, "fallback_rva": 225616, "resume_rva": 94833}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 2]`.

original_span: `0fcb8b550c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfdfffff`
native_hex: `0fcb8b550ce9c7e0fdff`

## Record 1812

R2 — qdv.dll. Addresses: `{"entry_rva": 94849, "guard_rva": 233904, "native_rva": 234032, "fallback_rva": 225648, "resume_rva": 94854}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 3]`.

original_span: `0fca0f6ec3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fdfffff`
native_hex: `0fca0f6ec3e94ce0fdff`

## Record 1813

R2 — qdv.dll. Addresses: `{"entry_rva": 95838, "guard_rva": 234048, "native_rva": 234176, "fallback_rva": 225680, "resume_rva": 95843}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 4]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efdeffff`
native_hex: `0fc80f6ec8e999e3fdff`

## Record 1814

R2 — qdv.dll. Addresses: `{"entry_rva": 112622, "guard_rva": 234192, "native_rva": 234320, "fallback_rva": 225712, "resume_rva": 112627}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 5]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fdeffff`
native_hex: `0fc8c1e810e99924feff`

## Record 1815

R2 — qdv.dll. Addresses: `{"entry_rva": 112768, "guard_rva": 234336, "native_rva": 234464, "fallback_rva": 225744, "resume_rva": 112773}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 6]`.

original_span: `0fc80f6ec8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fdeffff`
native_hex: `0fc80f6ec8e99b24feff`

## Record 1816

R2 — qdv.dll. Addresses: `{"entry_rva": 136377, "guard_rva": 234480, "native_rva": 234608, "fallback_rva": 225776, "resume_rva": 136382}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 7]`.

original_span: `0fc9894b04`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fddffff`
native_hex: `0fc9894b04e94480feff`

## Record 1817

R2 — qdv.dll. Addresses: `{"entry_rva": 136451, "guard_rva": 234624, "native_rva": 234752, "fallback_rva": 225808, "resume_rva": 136456}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 8]`.

original_span: `0fc9894b10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fddffff`
native_hex: `0fc9894b10e9fe7ffeff`

## Record 1818

R2 — qdv.dll. Addresses: `{"entry_rva": 136525, "guard_rva": 234768, "native_rva": 234896, "fallback_rva": 225840, "resume_rva": 136530}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 9]`.

original_span: `0fc9894b20`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfdcffff`
native_hex: `0fc9894b20e9b87ffeff`

## Record 1819

R2 — qdv.dll. Addresses: `{"entry_rva": 136599, "guard_rva": 234912, "native_rva": 235040, "fallback_rva": 225872, "resume_rva": 136604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 10]`.

original_span: `0fc9894b2c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fdcffff`
native_hex: `0fc9894b2ce9727ffeff`

## Record 1820

R2 — qdv.dll. Addresses: `{"entry_rva": 136673, "guard_rva": 235056, "native_rva": 235184, "fallback_rva": 225904, "resume_rva": 136678}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 11]`.

original_span: `0fc9894b3c`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfdbffff`
native_hex: `0fc9894b3ce92c7ffeff`

## Record 1821

R2 — qdv.dll. Addresses: `{"entry_rva": 136747, "guard_rva": 235200, "native_rva": 235328, "fallback_rva": 225936, "resume_rva": 136752}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 12]`.

original_span: `0fc9894b44`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96fdbffff`
native_hex: `0fc9894b44e9e67efeff`

## Record 1822

R2 — qdv.dll. Addresses: `{"entry_rva": 137489, "guard_rva": 235344, "native_rva": 235472, "fallback_rva": 225968, "resume_rva": 137494}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 13]`.

original_span: `0fca0f6ee2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffdaffff`
native_hex: `0fca0f6ee2e93c81feff`

## Record 1823

R2 — qdv.dll. Addresses: `{"entry_rva": 137863, "guard_rva": 235488, "native_rva": 235616, "fallback_rva": 226000, "resume_rva": 137868}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 14]`.

original_span: `0fc966890f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98fdaffff`
native_hex: `0fc966890fe92282feff`

## Record 1824

R2 — qdv.dll. Addresses: `{"entry_rva": 137972, "guard_rva": 235632, "native_rva": 235760, "fallback_rva": 226032, "resume_rva": 137977}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 15]`.

original_span: `0fca668917`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91fdaffff`
native_hex: `0fca668917e9ff81feff`

## Record 1825

R2 — qdv.dll. Addresses: `{"entry_rva": 138062, "guard_rva": 235776, "native_rva": 235904, "fallback_rva": 226064, "resume_rva": 138067}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "sites", 16]`.

original_span: `0fce668937`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afd9ffff`
native_hex: `0fce668937e9c981feff`

## Record 1826

R2 — qdv.dll. Addresses: `{"rva": 67856}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 0]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9f497fdff`

## Record 1827

R2 — qdv.dll. Addresses: `{"rva": 68002}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 1]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e96698fdff`

## Record 1828

R2 — qdv.dll. Addresses: `{"rva": 94828}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 2]`.

original_span: `0fcb8b550c`
fallback_hex: `9c86fbc1c31086fb9d8b550ce91001feff`

## Record 1829

R2 — qdv.dll. Addresses: `{"rva": 94849}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 3]`.

original_span: `0fca0f6ec3`
fallback_hex: `9c86f2c1c21086f29d0f6ec3e90501feff`

## Record 1830

R2 — qdv.dll. Addresses: `{"rva": 95838}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 4]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9c204feff`

## Record 1831

R2 — qdv.dll. Addresses: `{"rva": 112622}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 5]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e93246feff`

## Record 1832

R2 — qdv.dll. Addresses: `{"rva": 112768}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 6]`.

original_span: `0fc80f6ec8`
fallback_hex: `9c86e0c1c01086e09d0f6ec8e9a446feff`

## Record 1833

R2 — qdv.dll. Addresses: `{"rva": 136377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 7]`.

original_span: `0fc9894b04`
fallback_hex: `9c86e9c1c11086e99d894b04e9bda2feff`

## Record 1834

R2 — qdv.dll. Addresses: `{"rva": 136451}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 8]`.

original_span: `0fc9894b10`
fallback_hex: `9c86e9c1c11086e99d894b10e9e7a2feff`

## Record 1835

R2 — qdv.dll. Addresses: `{"rva": 136525}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 9]`.

original_span: `0fc9894b20`
fallback_hex: `9c86e9c1c11086e99d894b20e911a3feff`

## Record 1836

R2 — qdv.dll. Addresses: `{"rva": 136599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 10]`.

original_span: `0fc9894b2c`
fallback_hex: `9c86e9c1c11086e99d894b2ce93ba3feff`

## Record 1837

R2 — qdv.dll. Addresses: `{"rva": 136673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 11]`.

original_span: `0fc9894b3c`
fallback_hex: `9c86e9c1c11086e99d894b3ce965a3feff`

## Record 1838

R2 — qdv.dll. Addresses: `{"rva": 136747}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 12]`.

original_span: `0fc9894b44`
fallback_hex: `9c86e9c1c11086e99d894b44e98fa3feff`

## Record 1839

R2 — qdv.dll. Addresses: `{"rva": 137489}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 13]`.

original_span: `0fca0f6ee2`
fallback_hex: `9c86f2c1c21086f29d0f6ee2e955a6feff`

## Record 1840

R2 — qdv.dll. Addresses: `{"rva": 137863}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 14]`.

original_span: `0fc966890f`
fallback_hex: `9c86e9c1c11086e99d66890fe9aba7feff`

## Record 1841

R2 — qdv.dll. Addresses: `{"rva": 137972}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 15]`.

original_span: `0fca668917`
fallback_hex: `9c86f2c1c21086f29d668917e9f8a7feff`

## Record 1842

R2 — qdv.dll. Addresses: `{"rva": 138062}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[36, "new_changes", 16]`.

original_span: `0fce668937`
fallback_hex: `9c5089f086e0c1c01086e089c6589d668937e92ca8feff`

## Record 1843

R2 — qdvd.dll. Addresses: `{"entry_rva": 310256, "guard_rva": 380928, "native_rva": 381056, "fallback_rva": 364816, "resume_rva": 310261}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[37, "sites", 0]`.

original_span: `0fc8894508`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afc0ffff`
native_hex: `0fc8894508e96bebfeff`

## Record 1844

R2 — qdvd.dll. Addresses: `{"entry_rva": 310275, "guard_rva": 381072, "native_rva": 381200, "fallback_rva": 364848, "resume_rva": 310280}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[37, "sites", 1]`.

original_span: `0fc8c1e810`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fc0ffff`
native_hex: `0fc8c1e810e9eeeafeff`

## Record 1845

R2 — qdvd.dll. Addresses: `{"rva": 310256}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[37, "new_changes", 0]`.

original_span: `0fc8894508`
fallback_hex: `9c86e0c1c01086e09d894508e9d42affff`

## Record 1846

R2 — qdvd.dll. Addresses: `{"rva": 310275}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[37, "new_changes", 1]`.

original_span: `0fc8c1e810`
fallback_hex: `9c86e0c1c01086e09dc1e810e9c72affff`

## Record 1847

R2 — quartz.dll. Addresses: `{"entry_rva": 72968, "guard_rva": 1239552, "native_rva": 1239680, "fallback_rva": 1189136, "resume_rva": 72973}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 0]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9af3affff`
native_hex: `0fc90f7e0fe98332eeff`

## Record 1848

R2 — quartz.dll. Addresses: `{"entry_rva": 72992, "guard_rva": 1239696, "native_rva": 1239824, "fallback_rva": 1189168, "resume_rva": 72997}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 1]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93f3affff`
native_hex: `0fca0f7e13e90b32eeff`

## Record 1849

R2 — quartz.dll. Addresses: `{"entry_rva": 73091, "guard_rva": 1239840, "native_rva": 1239968, "fallback_rva": 1189200, "resume_rva": 73096}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 2]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cf39ffff`
native_hex: `0fc90f7e0fe9de31eeff`

## Record 1850

R2 — quartz.dll. Addresses: `{"entry_rva": 73112, "guard_rva": 1239984, "native_rva": 1240112, "fallback_rva": 1189232, "resume_rva": 73117}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 3]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95f39ffff`
native_hex: `0fca0f7e13e96331eeff`

## Record 1851

R2 — quartz.dll. Addresses: `{"entry_rva": 73211, "guard_rva": 1240128, "native_rva": 1240256, "fallback_rva": 1189264, "resume_rva": 73216}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 4]`.

original_span: `0fc90f7e0f`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ef38ffff`
native_hex: `0fc90f7e0fe93631eeff`

## Record 1852

R2 — quartz.dll. Addresses: `{"entry_rva": 73232, "guard_rva": 1240272, "native_rva": 1240400, "fallback_rva": 1189296, "resume_rva": 73237}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 5]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97f38ffff`
native_hex: `0fca0f7e13e9bb30eeff`

## Record 1853

R2 — quartz.dll. Addresses: `{"entry_rva": 73327, "guard_rva": 1240416, "native_rva": 1240544, "fallback_rva": 1189328, "resume_rva": 73332}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 6]`.

original_span: `0fc90f7eea`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90f38ffff`
native_hex: `0fc90f7eeae98a30eeff`

## Record 1854

R2 — quartz.dll. Addresses: `{"entry_rva": 73335, "guard_rva": 1240560, "native_rva": 1240688, "fallback_rva": 1189360, "resume_rva": 73340}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "sites", 7]`.

original_span: `0fca0f7e13`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99f37ffff`
native_hex: `0fca0f7e13e90230eeff`

## Record 1855

R2 — quartz.dll. Addresses: `{"rva": 72968}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 0]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe9ecf7eeff`

## Record 1856

R2 — quartz.dll. Addresses: `{"rva": 72992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 1]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e9e4f7eeff`

## Record 1857

R2 — quartz.dll. Addresses: `{"rva": 73091}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 2]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe927f8eeff`

## Record 1858

R2 — quartz.dll. Addresses: `{"rva": 73112}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 3]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e91cf8eeff`

## Record 1859

R2 — quartz.dll. Addresses: `{"rva": 73211}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 4]`.

original_span: `0fc90f7e0f`
fallback_hex: `9c86e9c1c11086e99d0f7e0fe95ff8eeff`

## Record 1860

R2 — quartz.dll. Addresses: `{"rva": 73232}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 5]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e954f8eeff`

## Record 1861

R2 — quartz.dll. Addresses: `{"rva": 73327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 6]`.

original_span: `0fc90f7eea`
fallback_hex: `9c86e9c1c11086e99d0f7eeae993f8eeff`

## Record 1862

R2 — quartz.dll. Addresses: `{"rva": 73335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[38, "new_changes", 7]`.

original_span: `0fca0f7e13`
fallback_hex: `9c86f2c1c21086f29d0f7e13e97bf8eeff`

## Record 1863

R2 — wbemcomn.dll. Addresses: `{"entry_rva": 24372, "guard_rva": 733184, "native_rva": 733312, "fallback_rva": 704592, "resume_rva": 24378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[39, "sites", 0]`.

original_span: `f00fc10133c0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ef8fffff`
native_hex: `f00fc10133c0e9af2ef5ff`

## Record 1864

R2 — wbemcomn.dll. Addresses: `{"rva": 24372}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[39, "new_changes", 0]`.

original_span: `f00fc10133c0`
fallback_hex: `f0010133c0e9e09ef5ff`

## Record 1865

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79294, "guard_rva": 278528, "native_rva": 278656, "fallback_rva": 274704, "resume_rva": 79299}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 0]`.

original_span: `0fc88b4d18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff0ffff`
native_hex: `0fc88b4d18e939f5fcff`

## Record 1866

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79320, "guard_rva": 278672, "native_rva": 278800, "fallback_rva": 274736, "resume_rva": 79325}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 1]`.

original_span: `0fc88b4d10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff0ffff`
native_hex: `0fc88b4d10e9c3f4fcff`

## Record 1867

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79357, "guard_rva": 278816, "native_rva": 278944, "fallback_rva": 274768, "resume_rva": 79362}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 2]`.

original_span: `0fc88b4d18`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfefffff`
native_hex: `0fc88b4d18e958f4fcff`

## Record 1868

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79385, "guard_rva": 278960, "native_rva": 279088, "fallback_rva": 274800, "resume_rva": 79390}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 3]`.

original_span: `0fc88b4d10`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fefffff`
native_hex: `0fc88b4d10e9e4f3fcff`

## Record 1869

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79431, "guard_rva": 279104, "native_rva": 279232, "fallback_rva": 274832, "resume_rva": 79437}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 4]`.

original_span: `0fc88b0e23c8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efeeffff`
native_hex: `0fc88b0e23c8e982f3fcff`

## Record 1870

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79450, "guard_rva": 279248, "native_rva": 279376, "fallback_rva": 274864, "resume_rva": 79457}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 5]`.

original_span: `0fc88b0e8b5524`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97feeffff`
native_hex: `0fc88b0e8b5524e905f3fcff`

## Record 1871

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79484, "guard_rva": 279392, "native_rva": 279520, "fallback_rva": 274896, "resume_rva": 79490}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 6]`.

original_span: `0fc88b0e0bc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90feeffff`
native_hex: `0fc88b0e0bc8e997f2fcff`

## Record 1872

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79523, "guard_rva": 279536, "native_rva": 279664, "fallback_rva": 274928, "resume_rva": 79529}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 7]`.

original_span: `0fc88b160bd0`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fedffff`
native_hex: `0fc88b160bd0e92ef2fcff`

## Record 1873

R2 — wmadmoe.dll. Addresses: `{"entry_rva": 79555, "guard_rva": 279680, "native_rva": 279808, "fallback_rva": 274960, "resume_rva": 79561}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "sites", 8]`.

original_span: `0fc88b0e0bc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fedffff`
native_hex: `0fc88b0e0bc8e9bef1fcff`

## Record 1874

R2 — wmadmoe.dll. Addresses: `{"rva": 79294}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 0]`.

original_span: `0fc88b4d18`
fallback_hex: `9c86e0c1c01086e09d8b4d18e9a204fdff`

## Record 1875

R2 — wmadmoe.dll. Addresses: `{"rva": 79320}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 1]`.

original_span: `0fc88b4d10`
fallback_hex: `9c86e0c1c01086e09d8b4d10e99c04fdff`

## Record 1876

R2 — wmadmoe.dll. Addresses: `{"rva": 79357}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 2]`.

original_span: `0fc88b4d18`
fallback_hex: `9c86e0c1c01086e09d8b4d18e9a104fdff`

## Record 1877

R2 — wmadmoe.dll. Addresses: `{"rva": 79385}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 3]`.

original_span: `0fc88b4d10`
fallback_hex: `9c86e0c1c01086e09d8b4d10e99d04fdff`

## Record 1878

R2 — wmadmoe.dll. Addresses: `{"rva": 79431}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 4]`.

original_span: `0fc88b0e23c8`
fallback_hex: `9c86e0c1c01086e09d8b0e23c8e9ab04fdff`

## Record 1879

R2 — wmadmoe.dll. Addresses: `{"rva": 79450}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 5]`.

original_span: `0fc88b0e8b5524`
fallback_hex: `9c86e0c1c01086e09d8b0e8b5524e99e04fdff`

## Record 1880

R2 — wmadmoe.dll. Addresses: `{"rva": 79484}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 6]`.

original_span: `0fc88b0e0bc8`
fallback_hex: `9c86e0c1c01086e09d8b0e0bc8e9a004fdff`

## Record 1881

R2 — wmadmoe.dll. Addresses: `{"rva": 79523}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 7]`.

original_span: `0fc88b160bd0`
fallback_hex: `9c86e0c1c01086e09d8b160bd0e9a704fdff`

## Record 1882

R2 — wmadmoe.dll. Addresses: `{"rva": 79555}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[40, "new_changes", 8]`.

original_span: `0fc88b0e0bc8`
fallback_hex: `9c86e0c1c01086e09d8b0e0bc8e9a704fdff`

## Record 1883

R2 — wmpvis.dll. Addresses: `{"entry_rva": 22329, "guard_rva": 524288, "native_rva": 524416, "fallback_rva": 520464, "resume_rva": 22339}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 0]`.

original_span: `0fcb23d9899d644e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff0ffff`
native_hex: `0fcb23d9899d644e0000e9b456f8ff`

## Record 1884

R2 — wmpvis.dll. Addresses: `{"entry_rva": 23132, "guard_rva": 524432, "native_rva": 524560, "fallback_rva": 520496, "resume_rva": 23137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 1]`.

original_span: `0fc8668bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93ff0ffff`
native_hex: `0fc8668bc3e94759f8ff`

## Record 1885

R2 — wmpvis.dll. Addresses: `{"entry_rva": 24311, "guard_rva": 524576, "native_rva": 524704, "fallback_rva": 520528, "resume_rva": 24316}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 2]`.

original_span: `0fc8668bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfefffff`
native_hex: `0fc8668bc3e9525df8ff`

## Record 1886

R2 — wmpvis.dll. Addresses: `{"entry_rva": 25648, "guard_rva": 524720, "native_rva": 524848, "fallback_rva": 520560, "resume_rva": 25658}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 3]`.

original_span: `0fcb23d9899d0c4c0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fefffff`
native_hex: `0fcb23d9899d0c4c0000e9fb61f8ff`

## Record 1887

R2 — wmpvis.dll. Addresses: `{"entry_rva": 29979, "guard_rva": 524864, "native_rva": 524992, "fallback_rva": 520592, "resume_rva": 29988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 4]`.

original_span: `0fc88ac425ff000000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efeeffff`
native_hex: `0fc88ac425ff000000e95672f8ff`

## Record 1888

R2 — wmpvis.dll. Addresses: `{"entry_rva": 30545, "guard_rva": 525008, "native_rva": 525136, "fallback_rva": 520624, "resume_rva": 30552}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 5]`.

original_span: `0fc82500ffffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97feeffff`
native_hex: `0fc82500ffffffe9fc73f8ff`

## Record 1889

R2 — wmpvis.dll. Addresses: `{"entry_rva": 30683, "guard_rva": 525152, "native_rva": 525280, "fallback_rva": 520656, "resume_rva": 30692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 6]`.

original_span: `0fcb8b0625ffffff00`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90feeffff`
native_hex: `0fcb8b0625ffffff00e9f673f8ff`

## Record 1890

R2 — wmpvis.dll. Addresses: `{"entry_rva": 37943, "guard_rva": 525296, "native_rva": 525424, "fallback_rva": 520688, "resume_rva": 37953}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 7]`.

original_span: `0fcb23d9899d0c4c0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fedffff`
native_hex: `0fcb23d9899d0c4c0000e9c28ff8ff`

## Record 1891

R2 — wmpvis.dll. Addresses: `{"entry_rva": 38664, "guard_rva": 525440, "native_rva": 525568, "fallback_rva": 520720, "resume_rva": 38672}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 8]`.

original_span: `0fc80183504c0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fedffff`
native_hex: `0fc80183504c0000e90392f8ff`

## Record 1892

R2 — wmpvis.dll. Addresses: `{"entry_rva": 44523, "guard_rva": 525584, "native_rva": 525712, "fallback_rva": 520752, "resume_rva": 44533}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 9]`.

original_span: `0fca23d189930c4c0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfecffff`
native_hex: `0fca23d189930c4c0000e956a8f8ff`

## Record 1893

R2 — wmpvis.dll. Addresses: `{"entry_rva": 45137, "guard_rva": 525728, "native_rva": 525856, "fallback_rva": 520784, "resume_rva": 45145}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 10]`.

original_span: `0fc80183504c0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fecffff`
native_hex: `0fc80183504c0000e92caaf8ff`

## Record 1894

R2 — wmpvis.dll. Addresses: `{"entry_rva": 49221, "guard_rva": 525872, "native_rva": 526000, "fallback_rva": 520816, "resume_rva": 49229}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 11]`.

original_span: `0fca8b8d40450000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9dfebffff`
native_hex: `0fca8b8d40450000e990b9f8ff`

## Record 1895

R2 — wmpvis.dll. Addresses: `{"entry_rva": 49333, "guard_rva": 526016, "native_rva": 526144, "fallback_rva": 520848, "resume_rva": 49341}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 12]`.

original_span: `0fca8b8d40450000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de96febffff`
native_hex: `0fca8b8d40450000e970b9f8ff`

## Record 1896

R2 — wmpvis.dll. Addresses: `{"entry_rva": 49462, "guard_rva": 526160, "native_rva": 526288, "fallback_rva": 520880, "resume_rva": 49470}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 13]`.

original_span: `0fca8b8d40450000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9ffeaffff`
native_hex: `0fca8b8d40450000e961b9f8ff`

## Record 1897

R2 — wmpvis.dll. Addresses: `{"entry_rva": 49775, "guard_rva": 526304, "native_rva": 526432, "fallback_rva": 520912, "resume_rva": 49783}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 14]`.

original_span: `0fca8995644b0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de98feaffff`
native_hex: `0fca8995644b0000e90abaf8ff`

## Record 1898

R2 — wmpvis.dll. Addresses: `{"entry_rva": 50192, "guard_rva": 526448, "native_rva": 526576, "fallback_rva": 520944, "resume_rva": 50200}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 15]`.

original_span: `0fca8b8d784e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de91feaffff`
native_hex: `0fca8b8d784e0000e91bbbf8ff`

## Record 1899

R2 — wmpvis.dll. Addresses: `{"entry_rva": 50247, "guard_rva": 526592, "native_rva": 526720, "fallback_rva": 520976, "resume_rva": 50255}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 16]`.

original_span: `0fca8b8d784e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9afe9ffff`
native_hex: `0fca8b8d784e0000e9c2baf8ff`

## Record 1900

R2 — wmpvis.dll. Addresses: `{"entry_rva": 50317, "guard_rva": 526736, "native_rva": 526864, "fallback_rva": 521008, "resume_rva": 50325}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 17]`.

original_span: `0fca8b8d784e0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de93fe9ffff`
native_hex: `0fca8b8d784e0000e978baf8ff`

## Record 1901

R2 — wmpvis.dll. Addresses: `{"entry_rva": 68633, "guard_rva": 526880, "native_rva": 527008, "fallback_rva": 521040, "resume_rva": 68639}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 18]`.

original_span: `0fcb8b063bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9cfe8ffff`
native_hex: `0fcb8b063bc2e97401f9ff`

## Record 1902

R2 — wmpvis.dll. Addresses: `{"entry_rva": 68740, "guard_rva": 527024, "native_rva": 527152, "fallback_rva": 521072, "resume_rva": 68746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 19]`.

original_span: `0fcb8b063bc2`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de95fe8ffff`
native_hex: `0fcb8b063bc2e94f01f9ff`

## Record 1903

R2 — wmpvis.dll. Addresses: `{"entry_rva": 69465, "guard_rva": 527168, "native_rva": 527296, "fallback_rva": 521104, "resume_rva": 69471}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 20]`.

original_span: `0fcb8b070bc3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9efe7ffff`
native_hex: `0fcb8b070bc3e99403f9ff`

## Record 1904

R2 — wmpvis.dll. Addresses: `{"entry_rva": 71040, "guard_rva": 527312, "native_rva": 527440, "fallback_rva": 521136, "resume_rva": 71046}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 21]`.

original_span: `0fc80b068907`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de97fe7ffff`
native_hex: `0fc80b068907e92b09f9ff`

## Record 1905

R2 — wmpvis.dll. Addresses: `{"entry_rva": 77964, "guard_rva": 527456, "native_rva": 527584, "fallback_rva": 521168, "resume_rva": 77972}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 22]`.

original_span: `0fca8bb504440000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de90fe7ffff`
native_hex: `0fca8bb504440000e9a723f9ff`

## Record 1906

R2 — wmpvis.dll. Addresses: `{"entry_rva": 78080, "guard_rva": 527600, "native_rva": 527728, "fallback_rva": 521200, "resume_rva": 78088}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 23]`.

original_span: `0fca8bb504440000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de99fe6ffff`
native_hex: `0fca8bb504440000e98b23f9ff`

## Record 1907

R2 — wmpvis.dll. Addresses: `{"entry_rva": 82218, "guard_rva": 527744, "native_rva": 527872, "fallback_rva": 521232, "resume_rva": 82226}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 24]`.

original_span: `0fc88983b0440000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de92fe6ffff`
native_hex: `0fc88983b0440000e92533f9ff`

## Record 1908

R2 — wmpvis.dll. Addresses: `{"entry_rva": 82645, "guard_rva": 527888, "native_rva": 528016, "fallback_rva": 521264, "resume_rva": 82653}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 25]`.

original_span: `0fc88983b0440000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9bfe5ffff`
native_hex: `0fc88983b0440000e94034f9ff`

## Record 1909

R2 — wmpvis.dll. Addresses: `{"entry_rva": 84302, "guard_rva": 528032, "native_rva": 528160, "fallback_rva": 521296, "resume_rva": 84312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "sites", 26]`.

original_span: `0fc88bd08b9df44d0000`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de94fe5ffff`
native_hex: `0fc88bd08b9df44d0000e9293af9ff`

## Record 1910

R2 — wmpvis.dll. Addresses: `{"rva": 22329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 0]`.

original_span: `0fcb23d9899d644e0000`
fallback_hex: `9c86fbc1c31086fb9d23d9899d644e0000e91d66f8ff`

## Record 1911

R2 — wmpvis.dll. Addresses: `{"rva": 23132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 1]`.

original_span: `0fc8668bc3`
fallback_hex: `9c86e0c1c01086e09d668bc3e92069f8ff`

## Record 1912

R2 — wmpvis.dll. Addresses: `{"rva": 24311}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 2]`.

original_span: `0fc8668bc3`
fallback_hex: `9c86e0c1c01086e09d668bc3e99b6df8ff`

## Record 1913

R2 — wmpvis.dll. Addresses: `{"rva": 25648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 3]`.

original_span: `0fcb23d9899d0c4c0000`
fallback_hex: `9c86fbc1c31086fb9d23d9899d0c4c0000e9b472f8ff`

## Record 1914

R2 — wmpvis.dll. Addresses: `{"rva": 29979}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 4]`.

original_span: `0fc88ac425ff000000`
fallback_hex: `9c86e0c1c01086e09d8ac425ff000000e97f83f8ff`

## Record 1915

R2 — wmpvis.dll. Addresses: `{"rva": 30545}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 5]`.

original_span: `0fc82500ffffff`
fallback_hex: `9c86e0c1c01086e09d2500ffffffe99585f8ff`

## Record 1916

R2 — wmpvis.dll. Addresses: `{"rva": 30683}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 6]`.

original_span: `0fcb8b0625ffffff00`
fallback_hex: `9c86fbc1c31086fb9d8b0625ffffff00e9ff85f8ff`

## Record 1917

R2 — wmpvis.dll. Addresses: `{"rva": 37943}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 7]`.

original_span: `0fcb23d9899d0c4c0000`
fallback_hex: `9c86fbc1c31086fb9d23d9899d0c4c0000e93ba2f8ff`

## Record 1918

R2 — wmpvis.dll. Addresses: `{"rva": 38664}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 8]`.

original_span: `0fc80183504c0000`
fallback_hex: `9c86e0c1c01086e09d0183504c0000e9eca4f8ff`

## Record 1919

R2 — wmpvis.dll. Addresses: `{"rva": 44523}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 9]`.

original_span: `0fca23d189930c4c0000`
fallback_hex: `9c86f2c1c21086f29d23d189930c4c0000e9afbbf8ff`

## Record 1920

R2 — wmpvis.dll. Addresses: `{"rva": 45137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 10]`.

original_span: `0fc80183504c0000`
fallback_hex: `9c86e0c1c01086e09d0183504c0000e9f5bdf8ff`

## Record 1921

R2 — wmpvis.dll. Addresses: `{"rva": 49221}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 11]`.

original_span: `0fca8b8d40450000`
fallback_hex: `9c86f2c1c21086f29d8b8d40450000e9c9cdf8ff`

## Record 1922

R2 — wmpvis.dll. Addresses: `{"rva": 49333}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 12]`.

original_span: `0fca8b8d40450000`
fallback_hex: `9c86f2c1c21086f29d8b8d40450000e919cef8ff`

## Record 1923

R2 — wmpvis.dll. Addresses: `{"rva": 49462}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 13]`.

original_span: `0fca8b8d40450000`
fallback_hex: `9c86f2c1c21086f29d8b8d40450000e97acef8ff`

## Record 1924

R2 — wmpvis.dll. Addresses: `{"rva": 49775}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 14]`.

original_span: `0fca8995644b0000`
fallback_hex: `9c86f2c1c21086f29d8995644b0000e993cff8ff`

## Record 1925

R2 — wmpvis.dll. Addresses: `{"rva": 50192}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 15]`.

original_span: `0fca8b8d784e0000`
fallback_hex: `9c86f2c1c21086f29d8b8d784e0000e914d1f8ff`

## Record 1926

R2 — wmpvis.dll. Addresses: `{"rva": 50247}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 16]`.

original_span: `0fca8b8d784e0000`
fallback_hex: `9c86f2c1c21086f29d8b8d784e0000e92bd1f8ff`

## Record 1927

R2 — wmpvis.dll. Addresses: `{"rva": 50317}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 17]`.

original_span: `0fca8b8d784e0000`
fallback_hex: `9c86f2c1c21086f29d8b8d784e0000e951d1f8ff`

## Record 1928

R2 — wmpvis.dll. Addresses: `{"rva": 68633}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 18]`.

original_span: `0fcb8b063bc2`
fallback_hex: `9c86fbc1c31086fb9d8b063bc2e9bd18f9ff`

## Record 1929

R2 — wmpvis.dll. Addresses: `{"rva": 68740}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 19]`.

original_span: `0fcb8b063bc2`
fallback_hex: `9c86fbc1c31086fb9d8b063bc2e90819f9ff`

## Record 1930

R2 — wmpvis.dll. Addresses: `{"rva": 69465}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 20]`.

original_span: `0fcb8b070bc3`
fallback_hex: `9c86fbc1c31086fb9d8b070bc3e9bd1bf9ff`

## Record 1931

R2 — wmpvis.dll. Addresses: `{"rva": 71040}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 21]`.

original_span: `0fc80b068907`
fallback_hex: `9c86e0c1c01086e09d0b068907e9c421f9ff`

## Record 1932

R2 — wmpvis.dll. Addresses: `{"rva": 77964}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 22]`.

original_span: `0fca8bb504440000`
fallback_hex: `9c86f2c1c21086f29d8bb504440000e9b03cf9ff`

## Record 1933

R2 — wmpvis.dll. Addresses: `{"rva": 78080}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 23]`.

original_span: `0fca8bb504440000`
fallback_hex: `9c86f2c1c21086f29d8bb504440000e9043df9ff`

## Record 1934

R2 — wmpvis.dll. Addresses: `{"rva": 82218}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 24]`.

original_span: `0fc88983b0440000`
fallback_hex: `9c86e0c1c01086e09d8983b0440000e90e4df9ff`

## Record 1935

R2 — wmpvis.dll. Addresses: `{"rva": 82645}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 25]`.

original_span: `0fc88983b0440000`
fallback_hex: `9c86e0c1c01086e09d8983b0440000e9994ef9ff`

## Record 1936

R2 — wmpvis.dll. Addresses: `{"rva": 84302}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[41, "new_changes", 26]`.

original_span: `0fc88bd08b9df44d0000`
fallback_hex: `9c86e0c1c01086e09d8bd08b9df44d0000e9f254f9ff`

## Record 1937

R2 — msaud32.acm. Addresses: `{"entry_rva": 50466, "guard_rva": 307200, "native_rva": 307328, "fallback_rva": 303376, "resume_rva": 50471}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[42, "sites", 0]`.

original_span: `0fc98bc1c3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff0ffff`
native_hex: `0fc98bc1c3e99d14fcff`

## Record 1938

R2 — msaud32.acm. Addresses: `{"rva": 50466}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[42, "new_changes", 0]`.

original_span: `0fc98bc1c3`
fallback_hex: `9c86e9c1c11086e99d8bc1c3e90624fcff`

## Record 1939

R2 — msadds32.ax. Addresses: `{"entry_rva": 27880, "guard_rva": 241664, "native_rva": 241792, "fallback_rva": 237840, "resume_rva": 27885}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[43, "sites", 0]`.

original_span: `0fc98bc1c3`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619de9aff0ffff`
native_hex: `0fc98bc1c3e963bcfcff`

## Record 1940

R2 — msadds32.ax. Addresses: `{"rva": 27880}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r2/PE/build.json`; JSON path `[43, "new_changes", 0]`.

original_span: `0fc98bc1c3`
fallback_hex: `9c86e9c1c11086e99d8bc1c3e9cccbfcff`

## Record 1949

R3 — not identified in this record. Addresses: `{"address": "0x4360"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 2, "instructions", 0]`.

instruction: `mov ecx, dword ptr [esp + 4]`
bytes: `8b4c2404`

## Record 1950

R3 — not identified in this record. Addresses: `{"address": "0x4364"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 2, "instructions", 1]`.

instruction: `mov eax, dword ptr [esp + 8]`
bytes: `8b442408`

## Record 1951

R3 — not identified in this record. Addresses: `{"address": "0x4368"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 2, "instructions", 2]`.

instruction: `xchg dword ptr [ecx], eax`
bytes: `8701`

## Record 1952

R3 — not identified in this record. Addresses: `{"address": "0x436a"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/kernel32-interlocked-audit.json`; JSON path `["kernel32", 2, "instructions", 3]`.

instruction: `ret 8`
bytes: `c20800`

## Record 2457

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18187, "guard_rva": 55104, "native_rva": 55232, "fallback_rva": 55248, "resume_rva": 18198}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 0]`.

original_span: `83c604f7d0b1100fc80fcb`
fallback_hex: `83c604f7d0b1109c86e0c1c01086e09d9c86fbc1c31086fb9de9286fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `83c604f7d0b1100fc80fcbe9466fffff`

## Record 2458

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18342, "guard_rva": 55280, "native_rva": 55408, "fallback_rva": 55426, "resume_rva": 18355}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 1]`.

original_span: `8b1683c604f7d2c645fe200fca`
fallback_hex: `8b1683c604f7d2c645fe209c86f2c1c21086f29de9186fffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb34`
native_hex: `8b1683c604f7d2c645fe200fcae9316fffff`

## Record 2459

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18421, "guard_rva": 55452, "native_rva": 55580, "fallback_rva": 55596, "resume_rva": 18432}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 2]`.

original_span: `8b1683c604f7d2b1100fca`
fallback_hex: `8b1683c604f7d2b1109c86f2c1c21086f29de9bd6effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604f7d2b1100fcae9d46effff`

## Record 2460

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18489, "guard_rva": 55620, "native_rva": 55748, "fallback_rva": 55764, "resume_rva": 18500}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 3]`.

original_span: `8b1683c604f7d2b1200fca`
fallback_hex: `8b1683c604f7d2b1209c86f2c1c21086f29de9596effff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604f7d2b1200fcae9706effff`

## Record 2461

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18547, "guard_rva": 55788, "native_rva": 55916, "fallback_rva": 55932, "resume_rva": 18558}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 4]`.

original_span: `8b1683c604f7d2b1200fca`
fallback_hex: `8b1683c604f7d2b1209c86f2c1c21086f29de9eb6dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604f7d2b1200fcae9026effff`

## Record 2462

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18619, "guard_rva": 55956, "native_rva": 56084, "fallback_rva": 56100, "resume_rva": 18630}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 5]`.

original_span: `8b1683c604f7d2b1200fca`
fallback_hex: `8b1683c604f7d2b1209c86f2c1c21086f29de98b6dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604f7d2b1200fcae9a26dffff`

## Record 2463

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18725, "guard_rva": 56124, "native_rva": 56252, "fallback_rva": 56272, "resume_rva": 18740}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 6]`.

original_span: `8b9e8000000083c604b1200fc80fcb`
fallback_hex: `8b9e8000000083c604b1209c86e0c1c01086e09d9c86fbc1c31086fb9de9426dffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb36`
native_hex: `8b9e8000000083c604b1200fc80fcbe9646dffff`

## Record 2464

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18808, "guard_rva": 56308, "native_rva": 56436, "fallback_rva": 56450, "resume_rva": 18817}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 7]`.

original_span: `8b1683c604b1100fca`
fallback_hex: `8b1683c604b1109c86f2c1c21086f29de9ea6cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb30`
native_hex: `8b1683c604b1100fcae9ff6cffff`

## Record 2465

R3 — nvdisp.drv. Addresses: `{"entry_rva": 18935, "guard_rva": 56472, "native_rva": 56600, "fallback_rva": 56616, "resume_rva": 18946}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 8]`.

original_span: `8b1683c604c645fa200fca`
fallback_hex: `8b1683c604c645fa209c86f2c1c21086f29de9c36cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604c645fa200fcae9da6cffff`

## Record 2466

R3 — nvdisp.drv. Addresses: `{"entry_rva": 19026, "guard_rva": 56640, "native_rva": 56768, "fallback_rva": 56784, "resume_rva": 19037}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 9]`.

original_span: `8b1683c604c645fe200fca`
fallback_hex: `8b1683c604c645fe209c86f2c1c21086f29de9766cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604c645fe200fcae98d6cffff`

## Record 2467

R3 — nvdisp.drv. Addresses: `{"entry_rva": 19167, "guard_rva": 56808, "native_rva": 56936, "fallback_rva": 56952, "resume_rva": 19178}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 10]`.

original_span: `8b1683c604c645fe200fca`
fallback_hex: `8b1683c604c645fe209c86f2c1c21086f29de95b6cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb32`
native_hex: `8b1683c604c645fe200fcae9726cffff`

## Record 2468

R3 — nvdisp.drv. Addresses: `{"entry_rva": 19304, "guard_rva": 56976, "native_rva": 57104, "fallback_rva": 57118, "resume_rva": 19313}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 11]`.

original_span: `8b1683c604b1200fca`
fallback_hex: `8b1683c604b1209c86f2c1c21086f29de93e6cffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb30`
native_hex: `8b1683c604b1200fcae9536cffff`

## Record 2469

R3 — nvdisp.drv. Addresses: `{"entry_rva": 19391, "guard_rva": 57140, "native_rva": 57268, "fallback_rva": 57282, "resume_rva": 19400}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 12]`.

original_span: `8b1683c604b1200fca`
fallback_hex: `8b1683c604b1209c86f2c1c21086f29de9f16bffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb30`
native_hex: `8b1683c604b1200fcae9066cffff`

## Record 2470

R3 — nvdisp.drv. Addresses: `{"entry_rva": 33547, "guard_rva": 57304, "native_rva": 57432, "fallback_rva": 57442, "resume_rva": 33552}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 13]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e99da2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e9aea2ffff`

## Record 2471

R3 — nvdisp.drv. Addresses: `{"entry_rva": 33575, "guard_rva": 57460, "native_rva": 57588, "fallback_rva": 57598, "resume_rva": 33580}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 14]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e91da2ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e92ea2ffff`

## Record 2472

R3 — nvdisp.drv. Addresses: `{"entry_rva": 34363, "guard_rva": 57616, "native_rva": 57744, "fallback_rva": 57754, "resume_rva": 34368}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 15]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e995a4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e9a6a4ffff`

## Record 2473

R3 — nvdisp.drv. Addresses: `{"entry_rva": 34391, "guard_rva": 57772, "native_rva": 57900, "fallback_rva": 57910, "resume_rva": 34396}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 16]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e915a4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e926a4ffff`

## Record 2474

R3 — nvdisp.drv. Addresses: `{"entry_rva": 39417, "guard_rva": 57928, "native_rva": 58056, "fallback_rva": 58066, "resume_rva": 39422}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 17]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e91bb7ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e92cb7ffff`

## Record 2475

R3 — nvdisp.drv. Addresses: `{"entry_rva": 39448, "guard_rva": 58084, "native_rva": 58212, "fallback_rva": 58222, "resume_rva": 39453}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 18]`.

original_span: `0fc8c1c808`
fallback_hex: `9c86e0c1c01086e09dc1c808e99eb6ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1c808e9afb6ffff`

## Record 2476

R3 — nvdisp.drv. Addresses: `{"entry_rva": 47296, "guard_rva": 58240, "native_rva": 58368, "fallback_rva": 58378, "resume_rva": 47301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 19]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e9aad4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1e808e9bbd4ffff`

## Record 2477

R3 — nvdisp.drv. Addresses: `{"entry_rva": 47398, "guard_rva": 58396, "native_rva": 58524, "fallback_rva": 58534, "resume_rva": 47403}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 20]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e974d4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1e808e985d4ffff`

## Record 2478

R3 — nvdisp.drv. Addresses: `{"entry_rva": 47508, "guard_rva": 58552, "native_rva": 58680, "fallback_rva": 58690, "resume_rva": 47513}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[4, "segments", 0, "sites", 21]`.

original_span: `0fc8c1e808`
fallback_hex: `9c86e0c1c01086e09dc1e808e946d4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8c1e808e957d4ffff`

## Record 2479

R3 — dibeng.dll. Addresses: `{"entry_rva": 13556, "guard_rva": 57072, "native_rva": 57200, "fallback_rva": 57212, "resume_rva": 13563}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 0]`.

original_span: `0fc88b0683ee04`
fallback_hex: `9c86e0c1c01086e09d8b0683ee04e96c55ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b0683ee04e97f55ffff`

## Record 2480

R3 — dibeng.dll. Addresses: `{"entry_rva": 13563, "guard_rva": 57232, "native_rva": 57360, "fallback_rva": 57372, "resume_rva": 13570}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 1]`.

original_span: `0fc88b1e83c604`
fallback_hex: `9c86e0c1c01086e09d8b1e83c604e9d354ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fc88b1e83c604e9e654ffff`

## Record 2481

R3 — dibeng.dll. Addresses: `{"entry_rva": 13594, "guard_rva": 57392, "native_rva": 57520, "fallback_rva": 57532, "resume_rva": 13601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 2]`.

original_span: `0fcb8b1e83ee04`
fallback_hex: `9c86fbc1c31086fb9d8b1e83ee04e95254ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b1e83ee04e96554ffff`

## Record 2482

R3 — dibeng.dll. Addresses: `{"entry_rva": 13601, "guard_rva": 57552, "native_rva": 57680, "fallback_rva": 57690, "resume_rva": 13606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 3]`.

original_span: `0fcb668b06`
fallback_hex: `9c86fbc1c31086fb9d668b06e9bb53ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b06e9cc53ffff`

## Record 2483

R3 — dibeng.dll. Addresses: `{"entry_rva": 13635, "guard_rva": 57708, "native_rva": 57836, "fallback_rva": 57846, "resume_rva": 13640}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 4]`.

original_span: `0fc8668b06`
fallback_hex: `9c86e0c1c01086e09d668b06e94153ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b06e95253ffff`

## Record 2484

R3 — dibeng.dll. Addresses: `{"entry_rva": 13643, "guard_rva": 57864, "native_rva": 57992, "fallback_rva": 58002, "resume_rva": 13648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 5]`.

original_span: `0fc8668b1e`
fallback_hex: `9c86e0c1c01086e09d668b1ee9ad52ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8668b1ee9be52ffff`

## Record 2485

R3 — dibeng.dll. Addresses: `{"entry_rva": 13677, "guard_rva": 58020, "native_rva": 58148, "fallback_rva": 58158, "resume_rva": 13682}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 6]`.

original_span: `0fcb668b1e`
fallback_hex: `9c86fbc1c31086fb9d668b1ee93352ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fcb668b1ee94452ffff`

## Record 2486

R3 — dibeng.dll. Addresses: `{"entry_rva": 13685, "guard_rva": 58176, "native_rva": 58304, "fallback_rva": 58316, "resume_rva": 13692}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 7]`.

original_span: `0fcb8b0683c604`
fallback_hex: `9c86fbc1c31086fb9d8b0683c604e99d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `0fcb8b0683c604e9b051ffff`

## Record 2487

R3 — dibeng.dll. Addresses: `{"entry_rva": 13732, "guard_rva": 58336, "native_rva": 58464, "fallback_rva": 58475, "resume_rva": 13738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 8]`.

original_span: `0fc80facd808`
fallback_hex: `9c86e0c1c01086e09d0facd808e92d51ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `0fc80facd808e93f51ffff`

## Record 2488

R3 — dibeng.dll. Addresses: `{"entry_rva": 13749, "guard_rva": 58496, "native_rva": 58624, "fallback_rva": 58634, "resume_rva": 13754}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[5, "segments", 0, "sites", 9]`.

original_span: `0fc8dd3306`
fallback_hex: `9c86e0c1c01086e09ddd3306e99f50ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0fc8dd3306e9b050ffff`

## Record 2489

R3 — diskvsd.vxd. Addresses: `{"entry_rva": 654, "guard_rva": 4096, "native_rva": 4224, "fallback_rva": 4237, "resume_rva": 662}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[6, "segments", 0, "sites", 0]`.

original_span: `8b83d70000000fc8`
fallback_hex: `8b83d70000009c86e0c1c01086e09de9f5f1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `8b83d70000000fc8e909f2ffff`

## Record 2490

R3 — diskvsd.vxd. Addresses: `{"entry_rva": 662, "guard_rva": 4260, "native_rva": 4388, "fallback_rva": 4403, "resume_rva": 672}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[6, "segments", 0, "sites", 1]`.

original_span: `8b8bdb00000032c90fc9`
fallback_hex: `8b8bdb00000032c99c86e9c1c11086e99de957f1ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb31`
native_hex: `8b8bdb00000032c90fc9e96df1ffff`

## Record 2491

R3 — diskvsd.vxd. Addresses: `{"entry_rva": 1720, "guard_rva": 4428, "native_rva": 4556, "fallback_rva": 4569, "resume_rva": 1728}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[6, "segments", 0, "sites", 2]`.

original_span: `8b8ed30000000fc9`
fallback_hex: `8b8ed30000009c86e9c1c11086e99de9d3f4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `8b8ed30000000fc9e9e7f4ffff`

## Record 2492

R3 — diskvsd.vxd. Addresses: `{"entry_rva": 1731, "guard_rva": 4592, "native_rva": 4720, "fallback_rva": 4733, "resume_rva": 1739}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/build.json`; JSON path `[6, "segments", 0, "sites", 3]`.

original_span: `8b8edb0000000fc9`
fallback_hex: `8b8edb0000009c86e9c1c11086e99de93af4ffff`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `8b8edb0000000fc9e94ef4ffff`

## Record 2539

R3 — ctndw.vxd. Addresses: `{"address": "0x5b00"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[46]`.

original_instruction: `bswap eax`

## Record 2540

R3 — ctndw.vxd. Addresses: `{"address": "0x6aac"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[47]`.

original_instruction: `bswap eax`

## Record 2541

R3 — ctndw.vxd. Addresses: `{"address": "0x6efa"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[48]`.

original_instruction: `bswap eax`

## Record 2542

R3 — t20n3.vxd. Addresses: `{"address": "0x24d0"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[49]`.

original_instruction: `bswap eax`

## Record 2543

R3 — t20n3.vxd. Addresses: `{"address": "0x24e4"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[50]`.

original_instruction: `bswap eax`

## Record 2544

R3 — t20n3.vxd. Addresses: `{"address": "0x2b06"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[51]`.

original_instruction: `bswap eax`

## Record 2545

R3 — t20n3.vxd. Addresses: `{"address": "0x2fdc"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[52]`.

original_instruction: `bswap eax`

## Record 2546

R3 — t30n3.vxd. Addresses: `{"address": "0x2430"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[53]`.

original_instruction: `bswap eax`

## Record 2547

R3 — t30n3.vxd. Addresses: `{"address": "0x2444"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[54]`.

original_instruction: `bswap eax`

## Record 2548

R3 — t30n3.vxd. Addresses: `{"address": "0x2a66"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[55]`.

original_instruction: `bswap eax`

## Record 2549

R3 — t30n3.vxd. Addresses: `{"address": "0x2f3c"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[56]`.

original_instruction: `bswap eax`

## Record 2550

R3 — not identified in this record. Addresses: `{"address": "0x11e6"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[57]`.

original_instruction: `bswap esp`

## Record 2551

R3 — diskvsd.vxd. Addresses: `{"address": "0x294"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[58]`.

original_instruction: `bswap eax`

## Record 2552

R3 — diskvsd.vxd. Addresses: `{"address": "0x29e"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[59]`.

original_instruction: `bswap ecx`

## Record 2553

R3 — diskvsd.vxd. Addresses: `{"address": "0x6be"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[60]`.

original_instruction: `bswap ecx`

## Record 2554

R3 — diskvsd.vxd. Addresses: `{"address": "0x6c9"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[61]`.

original_instruction: `bswap ecx`

## Record 2555

R3 — unimodem.vxd. Addresses: `{"address": "0x3df"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[62]`.

original_instruction: `bswap ebp`

## Record 2556

R3 — vpicd.vxd. Addresses: `{"address": "0xb02"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[63]`.

original_instruction: `bswap ebp`

## Record 2557

R3 — vpicd.vxd. Addresses: `{"address": "0xdb4"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[64]`.

original_instruction: `bswap ebp`

## Record 2558

R3 — vtdapi.vxd. Addresses: `{"address": "0x1ec"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/native/VxD-review.json`; JSON path `[65]`.

original_instruction: `bswap ebp`

## Record 2709

R3 — 1394bus.sys. Addresses: `{"entry_rva": 7231, "guard_rva": 65664, "native_rva": 65792, "fallback_rva": 65802, "resume_rva": 7236}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 0]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e93a1bffff`

## Record 2710

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8637, "guard_rva": 65824, "native_rva": 65824, "fallback_rva": 65824, "resume_rva": 8648}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 1]`.

original_span: `8b7d9889431c8b45dc8b30`
guard_hex: ``
native_hex: `8b7d9889431c8b45dc8b30e99820ffff`

## Record 2711

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8759, "guard_rva": 65840, "native_rva": 65968, "fallback_rva": 65975, "resume_rva": 8761}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 2]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e98220ffff`

## Record 2712

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8782, "guard_rva": 66000, "native_rva": 66128, "fallback_rva": 66138, "resume_rva": 8787}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 3]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9f91fffff`

## Record 2713

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8809, "guard_rva": 66160, "native_rva": 66288, "fallback_rva": 66298, "resume_rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 4]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9741fffff`

## Record 2714

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8763, "guard_rva": 66320, "native_rva": 66320, "fallback_rva": 66320, "resume_rva": 8774}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 5]`.

original_span: `8b45ec668b400c663d0400`
guard_hex: ``
native_hex: `8b45ec668b400c663d0400e9261fffff`

## Record 2715

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8869, "guard_rva": 66336, "native_rva": 66464, "fallback_rva": 66471, "resume_rva": 8871}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 6]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9001fffff`

## Record 2716

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8935, "guard_rva": 66496, "native_rva": 66624, "fallback_rva": 66634, "resume_rva": 8940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 7]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9a21effff`

## Record 2717

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8886, "guard_rva": 66656, "native_rva": 66656, "fallback_rva": 66656, "resume_rva": 8896}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 8]`.

original_span: `8b45ec897b1c668b400c`
guard_hex: ``
native_hex: `8b45ec897b1c668b400ce9511effff`

## Record 2718

R3 — 1394bus.sys. Addresses: `{"entry_rva": 8983, "guard_rva": 66672, "native_rva": 66800, "fallback_rva": 66807, "resume_rva": 8985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 9]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9221effff`

## Record 2719

R3 — 1394bus.sys. Addresses: `{"entry_rva": 9025, "guard_rva": 66832, "native_rva": 66960, "fallback_rva": 66970, "resume_rva": 9030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 10]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ac1dffff`

## Record 2720

R3 — 1394bus.sys. Addresses: `{"entry_rva": 9004, "guard_rva": 66992, "native_rva": 66992, "fallback_rva": 66992, "resume_rva": 9016}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 11]`.

original_span: `d1e98b44011089450c8b450c`
guard_hex: ``
native_hex: `d1e98b44011089450c8b450ce9771dffff`

## Record 2721

R3 — 1394bus.sys. Addresses: `{"entry_rva": 9053, "guard_rva": 67024, "native_rva": 67152, "fallback_rva": 67159, "resume_rva": 9055}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 12]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9081dffff`

## Record 2722

R3 — 1394bus.sys. Addresses: `{"entry_rva": 9093, "guard_rva": 67184, "native_rva": 67312, "fallback_rva": 67322, "resume_rva": 9098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 13]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9901cffff`

## Record 2723

R3 — 1394bus.sys. Addresses: `{"entry_rva": 13469, "guard_rva": 67344, "native_rva": 67472, "fallback_rva": 67482, "resume_rva": 13474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 14]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9082dffff`

## Record 2724

R3 — 1394bus.sys. Addresses: `{"entry_rva": 13551, "guard_rva": 67504, "native_rva": 67632, "fallback_rva": 67642, "resume_rva": 13556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 15]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9ba2cffff`

## Record 2725

R3 — 1394bus.sys. Addresses: `{"entry_rva": 22746, "guard_rva": 67664, "native_rva": 67792, "fallback_rva": 67802, "resume_rva": 22751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 16]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e90550ffff`

## Record 2726

R3 — 1394bus.sys. Addresses: `{"entry_rva": 22824, "guard_rva": 67824, "native_rva": 67952, "fallback_rva": 67962, "resume_rva": 22829}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 17]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9b34fffff`

## Record 2727

R3 — 1394bus.sys. Addresses: `{"entry_rva": 30436, "guard_rva": 67984, "native_rva": 68112, "fallback_rva": 68122, "resume_rva": 30441}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 18]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9cf6cffff`

## Record 2728

R3 — 1394bus.sys. Addresses: `{"entry_rva": 30945, "guard_rva": 68144, "native_rva": 68272, "fallback_rva": 68282, "resume_rva": 30950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 19]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92c6effff`

## Record 2729

R3 — 1394bus.sys. Addresses: `{"entry_rva": 35972, "guard_rva": 68304, "native_rva": 68432, "fallback_rva": 68442, "resume_rva": 35977}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 20]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92f81ffff`

## Record 2730

R3 — 1394bus.sys. Addresses: `{"entry_rva": 36417, "guard_rva": 68464, "native_rva": 68592, "fallback_rva": 68602, "resume_rva": 36422}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 21]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e94c82ffff`

## Record 2731

R3 — 1394bus.sys. Addresses: `{"entry_rva": 37890, "guard_rva": 68624, "native_rva": 68752, "fallback_rva": 68762, "resume_rva": 37895}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 22]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96d87ffff`

## Record 2732

R3 — 1394bus.sys. Addresses: `{"entry_rva": 37906, "guard_rva": 68784, "native_rva": 68912, "fallback_rva": 68922, "resume_rva": 37911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 23]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9dd86ffff`

## Record 2733

R3 — 1394bus.sys. Addresses: `{"entry_rva": 37988, "guard_rva": 68944, "native_rva": 69072, "fallback_rva": 69082, "resume_rva": 37993}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 24]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f86ffff`

## Record 2734

R3 — 1394bus.sys. Addresses: `{"entry_rva": 38012, "guard_rva": 69104, "native_rva": 69232, "fallback_rva": 69242, "resume_rva": 38017}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "sites", 25]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90786ffff`

## Record 2735

R3 — 1394bus.sys. Addresses: `{"rva": 7231}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 0]`.

fallback_hex: `8b45ec9c86e0c1c01086e09de9291bffff`

## Record 2736

R3 — 1394bus.sys. Addresses: `{"rva": 8637}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 1]`.

fallback_hex: `8b7d9889431c8b45dc8b30e99820ffff`

## Record 2737

R3 — 1394bus.sys. Addresses: `{"rva": 8759, "bridge_rva": 8642}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 2]`.

fallback_hex: `9c86e0c1c01086e09de97420ffff`

## Record 2738

R3 — 1394bus.sys. Addresses: `{"rva": 8782}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 3]`.

fallback_hex: `8b45a09c86e0c1c01086e09de9e81fffff`

## Record 2739

R3 — 1394bus.sys. Addresses: `{"rva": 8809}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 4]`.

fallback_hex: `8b45a09c86e0c1c01086e09de9631fffff`

## Record 2740

R3 — 1394bus.sys. Addresses: `{"rva": 8763}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 5]`.

fallback_hex: `8b45ec668b400c663d0400e9261fffff`

## Record 2741

R3 — 1394bus.sys. Addresses: `{"rva": 8869, "bridge_rva": 8768}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 6]`.

fallback_hex: `9c86e0c1c01086e09de9f21effff`

## Record 2742

R3 — 1394bus.sys. Addresses: `{"rva": 8935}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 7]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9911effff`

## Record 2743

R3 — 1394bus.sys. Addresses: `{"rva": 8886}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 8]`.

fallback_hex: `8b45ec897b1c668b400ce9511effff`

## Record 2744

R3 — 1394bus.sys. Addresses: `{"rva": 8983, "bridge_rva": 8891}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 9]`.

fallback_hex: `9c86e0c1c01086e09de9141effff`

## Record 2745

R3 — 1394bus.sys. Addresses: `{"rva": 9025}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 10]`.

fallback_hex: `8b450c9c86e0c1c01086e09de99b1dffff`

## Record 2746

R3 — 1394bus.sys. Addresses: `{"rva": 9004}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 11]`.

fallback_hex: `d1e98b44011089450c8b450ce9771dffff`

## Record 2747

R3 — 1394bus.sys. Addresses: `{"rva": 9053, "bridge_rva": 9009}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 12]`.

fallback_hex: `9c86e0c1c01086e09de9fa1cffff`

## Record 2748

R3 — 1394bus.sys. Addresses: `{"rva": 9093}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 13]`.

fallback_hex: `8b450c9c86e0c1c01086e09de97f1cffff`

## Record 2749

R3 — 1394bus.sys. Addresses: `{"rva": 13469}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 14]`.

fallback_hex: `8b45f09c86e0c1c01086e09de9f72cffff`

## Record 2750

R3 — 1394bus.sys. Addresses: `{"rva": 13551}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 15]`.

fallback_hex: `8b45f09c86e0c1c01086e09de9a92cffff`

## Record 2751

R3 — 1394bus.sys. Addresses: `{"rva": 22746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 16]`.

fallback_hex: `8b45109c86e0c1c01086e09de9f44fffff`

## Record 2752

R3 — 1394bus.sys. Addresses: `{"rva": 22824}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 17]`.

fallback_hex: `8b45109c86e0c1c01086e09de9a24fffff`

## Record 2753

R3 — 1394bus.sys. Addresses: `{"rva": 30436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 18]`.

fallback_hex: `8b45089c86e0c1c01086e09de9be6cffff`

## Record 2754

R3 — 1394bus.sys. Addresses: `{"rva": 30945}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 19]`.

fallback_hex: `8b45089c86e0c1c01086e09de91b6effff`

## Record 2755

R3 — 1394bus.sys. Addresses: `{"rva": 35972}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 20]`.

fallback_hex: `8b450c9c86e0c1c01086e09de91e81ffff`

## Record 2756

R3 — 1394bus.sys. Addresses: `{"rva": 36417}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 21]`.

fallback_hex: `8b45f49c86e0c1c01086e09de93b82ffff`

## Record 2757

R3 — 1394bus.sys. Addresses: `{"rva": 37890}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 22]`.

fallback_hex: `8b45089c86e0c1c01086e09de95c87ffff`

## Record 2758

R3 — 1394bus.sys. Addresses: `{"rva": 37906}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 23]`.

fallback_hex: `8b45089c86e0c1c01086e09de9cc86ffff`

## Record 2759

R3 — 1394bus.sys. Addresses: `{"rva": 37988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 24]`.

fallback_hex: `8b45089c86e0c1c01086e09de97e86ffff`

## Record 2760

R3 — 1394bus.sys. Addresses: `{"rva": 38012}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[9, "new_changes", 25]`.

fallback_hex: `8b45089c86e0c1c01086e09de9f685ffff`

## Record 2761

R3 — ohci1394.sys. Addresses: `{"entry_rva": 1273, "guard_rva": 54976, "native_rva": 55104, "fallback_rva": 55114, "resume_rva": 1278}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 0]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9b42dffff`

## Record 2762

R3 — ohci1394.sys. Addresses: `{"entry_rva": 1576, "guard_rva": 55136, "native_rva": 55264, "fallback_rva": 55274, "resume_rva": 1581}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 1]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9432effff`

## Record 2763

R3 — ohci1394.sys. Addresses: `{"entry_rva": 1741, "guard_rva": 55296, "native_rva": 55424, "fallback_rva": 55434, "resume_rva": 1746}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 2]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9482effff`

## Record 2764

R3 — ohci1394.sys. Addresses: `{"entry_rva": 12151, "guard_rva": 55456, "native_rva": 55584, "fallback_rva": 55594, "resume_rva": 12156}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 3]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e95256ffff`

## Record 2765

R3 — ohci1394.sys. Addresses: `{"entry_rva": 12240, "guard_rva": 55616, "native_rva": 55744, "fallback_rva": 55754, "resume_rva": 12245}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 4]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e90b56ffff`

## Record 2766

R3 — ohci1394.sys. Addresses: `{"entry_rva": 12615, "guard_rva": 55776, "native_rva": 55904, "fallback_rva": 55914, "resume_rva": 12620}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 5]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e9e256ffff`

## Record 2767

R3 — ohci1394.sys. Addresses: `{"entry_rva": 12707, "guard_rva": 55936, "native_rva": 56064, "fallback_rva": 56074, "resume_rva": 12712}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "sites", 6]`.

original_span: `8b45dc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45dc0fc8e99e56ffff`

## Record 2768

R3 — ohci1394.sys. Addresses: `{"rva": 1273}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 0]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9a32dffff`

## Record 2769

R3 — ohci1394.sys. Addresses: `{"rva": 1576}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 1]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9322effff`

## Record 2770

R3 — ohci1394.sys. Addresses: `{"rva": 1741}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 2]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9372effff`

## Record 2771

R3 — ohci1394.sys. Addresses: `{"rva": 12151}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 3]`.

fallback_hex: `8b45f49c86e0c1c01086e09de94156ffff`

## Record 2772

R3 — ohci1394.sys. Addresses: `{"rva": 12240}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 4]`.

fallback_hex: `8b45f49c86e0c1c01086e09de9fa55ffff`

## Record 2773

R3 — ohci1394.sys. Addresses: `{"rva": 12615}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 5]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de9d156ffff`

## Record 2774

R3 — ohci1394.sys. Addresses: `{"rva": 12707}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[10, "new_changes", 6]`.

fallback_hex: `8b45dc9c86e0c1c01086e09de98d56ffff`

## Record 2775

R3 — sbp2port.sys. Addresses: `{"entry_rva": 15262, "guard_rva": 52096, "native_rva": 52224, "fallback_rva": 52234, "resume_rva": 15267}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "sites", 0]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9996fffff`

## Record 2776

R3 — sbp2port.sys. Addresses: `{"entry_rva": 15287, "guard_rva": 52256, "native_rva": 52384, "fallback_rva": 52394, "resume_rva": 15292}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "sites", 1]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9126fffff`

## Record 2777

R3 — sbp2port.sys. Addresses: `{"entry_rva": 23109, "guard_rva": 52416, "native_rva": 52544, "fallback_rva": 52554, "resume_rva": 23114}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "sites", 2]`.

original_span: `8b45fc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45fc0fc8e9008dffff`

## Record 2778

R3 — sbp2port.sys. Addresses: `{"entry_rva": 23181, "guard_rva": 52576, "native_rva": 52704, "fallback_rva": 52714, "resume_rva": 23186}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "sites", 3]`.

original_span: `8b45fc0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45fc0fc8e9a88cffff`

## Record 2779

R3 — sbp2port.sys. Addresses: `{"rva": 15262}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "new_changes", 0]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9886fffff`

## Record 2780

R3 — sbp2port.sys. Addresses: `{"rva": 15287}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "new_changes", 1]`.

fallback_hex: `8b450c9c86e0c1c01086e09de9016fffff`

## Record 2781

R3 — sbp2port.sys. Addresses: `{"rva": 23109}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "new_changes", 2]`.

fallback_hex: `8b45fc9c86e0c1c01086e09de9ef8cffff`

## Record 2782

R3 — sbp2port.sys. Addresses: `{"rva": 23181}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[11, "new_changes", 3]`.

fallback_hex: `8b45fc9c86e0c1c01086e09de9978cffff`

## Record 2783

R3 — 61883.sys. Addresses: `{"entry_rva": 5940, "guard_rva": 29024, "native_rva": 29152, "fallback_rva": 29162, "resume_rva": 5945}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[12, "sites", 0]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e94fa5ffff`

## Record 2784

R3 — 61883.sys. Addresses: `{"rva": 5940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[12, "new_changes", 0]`.

fallback_hex: `8b450c9c86e0c1c01086e09de93ea5ffff`

## Record 2785

R3 — qdv.dll. Addresses: `{"entry_rva": 137727, "guard_rva": 245760, "native_rva": 245760, "fallback_rva": 245760, "resume_rva": 137738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "sites", 0]`.

original_span: `8950048b75f88b0c8e0bcb`
guard_hex: ``
native_hex: `8950048b75f88b0c8e0bcbe9fa59feff`

## Record 2786

R3 — qdv.dll. Addresses: `{"entry_rva": 137854, "guard_rva": 245776, "native_rva": 245904, "fallback_rva": 245911, "resume_rva": 137856}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "sites", 1]`.

original_span: `0fc9`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc9e9e959feff`

## Record 2787

R3 — qdv.dll. Addresses: `{"entry_rva": 137868, "guard_rva": 245936, "native_rva": 245936, "fallback_rva": 245936, "resume_rva": 137878}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "sites", 2]`.

original_span: `8b550c8b0a83e902890a`
guard_hex: ``
native_hex: `8b550c8b0a83e902890ae9d759feff`

## Record 2788

R3 — qdv.dll. Addresses: `{"entry_rva": 137963, "guard_rva": 245952, "native_rva": 246080, "fallback_rva": 246087, "resume_rva": 137965}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "sites", 3]`.

original_span: `0fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcae9a659feff`

## Record 2789

R3 — qdv.dll. Addresses: `{"entry_rva": 138047, "guard_rva": 246112, "native_rva": 246240, "fallback_rva": 246250, "resume_rva": 138052}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "sites", 4]`.

original_span: `0f7ee60fce`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `0f7ee60fcee95a59feff`

## Record 2790

R3 — qdv.dll. Addresses: `{"rva": 137727}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "new_changes", 0]`.

fallback_hex: `8950048b75f88b0c8e0bcbe9fa59feff`

## Record 2791

R3 — qdv.dll. Addresses: `{"rva": 137854, "bridge_rva": 137732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "new_changes", 1]`.

fallback_hex: `9c86e9c1c11086e99de9db59feff`

## Record 2792

R3 — qdv.dll. Addresses: `{"rva": 137868}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "new_changes", 2]`.

fallback_hex: `8b550c8b0a83e902890ae9d759feff`

## Record 2793

R3 — qdv.dll. Addresses: `{"rva": 137963, "bridge_rva": 137873}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "new_changes", 3]`.

fallback_hex: `9c86f2c1c21086f29de99859feff`

## Record 2794

R3 — qdv.dll. Addresses: `{"rva": 138047}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[13, "new_changes", 4]`.

fallback_hex: `0f7ee69c5089f086e0c1c01086e089c6589de94359feff`

## Record 2795

R3 — wmpvis.dll. Addresses: `{"entry_rva": 30463, "guard_rva": 532480, "native_rva": 532480, "fallback_rva": 532480, "resume_rva": 30475}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 0]`.

original_span: `8b4d088981644e00008b4508`
guard_hex: ``
native_hex: `8b4d088981644e00008b4508e9fa56f8ff`

## Record 2796

R3 — wmpvis.dll. Addresses: `{"entry_rva": 30554, "guard_rva": 532512, "native_rva": 532640, "fallback_rva": 532647, "resume_rva": 30556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 1]`.

original_span: `0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fc8e9b556f8ff`

## Record 2797

R3 — wmpvis.dll. Addresses: `{"entry_rva": 49693, "guard_rva": 532672, "native_rva": 532672, "fallback_rva": 532672, "resume_rva": 49703}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 2]`.

original_span: `83a07c4b000000c1e102`
guard_hex: ``
native_hex: `83a07c4b000000c1e102e958a1f8ff`

## Record 2798

R3 — wmpvis.dll. Addresses: `{"entry_rva": 49821, "guard_rva": 532688, "native_rva": 532816, "fallback_rva": 532823, "resume_rva": 49823}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 3]`.

original_span: `0fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcae948a1f8ff`

## Record 2799

R3 — wmpvis.dll. Addresses: `{"entry_rva": 50417, "guard_rva": 532848, "native_rva": 532976, "fallback_rva": 532989, "resume_rva": 50425}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 4]`.

original_span: `2b95e04c00000fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `2b95e04c00000fcae9fca2f8ff`

## Record 2800

R3 — wmpvis.dll. Addresses: `{"entry_rva": 50535, "guard_rva": 533024, "native_rva": 533152, "fallback_rva": 533165, "resume_rva": 50543}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 5]`.

original_span: `2b95e04c00000fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `2b95e04c00000fcae9c2a2f8ff`

## Record 2801

R3 — wmpvis.dll. Addresses: `{"entry_rva": 50591, "guard_rva": 533200, "native_rva": 533200, "fallback_rva": 533200, "resume_rva": 50601}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 6]`.

original_span: `8b8d404500008bd903db`
guard_hex: ``
native_hex: `8b8d404500008bd903dbe9caa2f8ff`

## Record 2802

R3 — wmpvis.dll. Addresses: `{"entry_rva": 50698, "guard_rva": 533216, "native_rva": 533344, "fallback_rva": 533351, "resume_rva": 50700}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 7]`.

original_span: `0fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcae9a5a2f8ff`

## Record 2803

R3 — wmpvis.dll. Addresses: `{"entry_rva": 50894, "guard_rva": 533376, "native_rva": 533504, "fallback_rva": 533517, "resume_rva": 50902}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 8]`.

original_span: `2b95e04c00000fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `2b95e04c00000fcae9c9a2f8ff`

## Record 2804

R3 — wmpvis.dll. Addresses: `{"entry_rva": 51098, "guard_rva": 533552, "native_rva": 533680, "fallback_rva": 533693, "resume_rva": 51106}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 9]`.

original_span: `2b95e04c00000fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2f`
native_hex: `2b95e04c00000fcae9e5a2f8ff`

## Record 2805

R3 — wmpvis.dll. Addresses: `{"entry_rva": 51398, "guard_rva": 533728, "native_rva": 533728, "fallback_rva": 533728, "resume_rva": 51408}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 10]`.

original_span: `8bd903db03db2bfb8b07`
guard_hex: ``
native_hex: `8bd903db03db2bfb8b07e9e1a3f8ff`

## Record 2806

R3 — wmpvis.dll. Addresses: `{"entry_rva": 51527, "guard_rva": 533744, "native_rva": 533872, "fallback_rva": 533879, "resume_rva": 51529}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 11]`.

original_span: `0fca`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcae9d2a3f8ff`

## Record 2807

R3 — wmpvis.dll. Addresses: `{"entry_rva": 70659, "guard_rva": 533904, "native_rva": 533904, "fallback_rva": 533904, "resume_rva": 70673}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 12]`.

original_span: `558bec8b450853568b88a8440000`
guard_hex: ``
native_hex: `558bec8b450853568b88a8440000e96eeef8ff`

## Record 2808

R3 — wmpvis.dll. Addresses: `{"entry_rva": 70778, "guard_rva": 533936, "native_rva": 534064, "fallback_rva": 534071, "resume_rva": 70780}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "sites", 13]`.

original_span: `0fcb`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb29`
native_hex: `0fcbe945eef8ff`

## Record 2809

R3 — wmpvis.dll. Addresses: `{"rva": 30463}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 0]`.

fallback_hex: `8b4d088981644e00008b4508e9fa56f8ff`

## Record 2810

R3 — wmpvis.dll. Addresses: `{"rva": 30554, "bridge_rva": 30468}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 1]`.

fallback_hex: `9c86e0c1c01086e09de9a756f8ff`

## Record 2811

R3 — wmpvis.dll. Addresses: `{"rva": 49693}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 2]`.

fallback_hex: `83a07c4b000000c1e102e958a1f8ff`

## Record 2812

R3 — wmpvis.dll. Addresses: `{"rva": 49821, "bridge_rva": 49698}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 3]`.

fallback_hex: `9c86f2c1c21086f29de93aa1f8ff`

## Record 2813

R3 — wmpvis.dll. Addresses: `{"rva": 50417}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 4]`.

fallback_hex: `2b95e04c00009c86f2c1c21086f29de9e8a2f8ff`

## Record 2814

R3 — wmpvis.dll. Addresses: `{"rva": 50535}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 5]`.

fallback_hex: `2b95e04c00009c86f2c1c21086f29de9aea2f8ff`

## Record 2815

R3 — wmpvis.dll. Addresses: `{"rva": 50591}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 6]`.

fallback_hex: `8b8d404500008bd903dbe9caa2f8ff`

## Record 2816

R3 — wmpvis.dll. Addresses: `{"rva": 50698, "bridge_rva": 50596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 7]`.

fallback_hex: `9c86f2c1c21086f29de997a2f8ff`

## Record 2817

R3 — wmpvis.dll. Addresses: `{"rva": 50894}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 8]`.

fallback_hex: `2b95e04c00009c86f2c1c21086f29de9b5a2f8ff`

## Record 2818

R3 — wmpvis.dll. Addresses: `{"rva": 51098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 9]`.

fallback_hex: `2b95e04c00009c86f2c1c21086f29de9d1a2f8ff`

## Record 2819

R3 — wmpvis.dll. Addresses: `{"rva": 51398}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 10]`.

fallback_hex: `8bd903db03db2bfb8b07e9e1a3f8ff`

## Record 2820

R3 — wmpvis.dll. Addresses: `{"rva": 51527, "bridge_rva": 51403}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 11]`.

fallback_hex: `9c86f2c1c21086f29de9c4a3f8ff`

## Record 2821

R3 — wmpvis.dll. Addresses: `{"rva": 70659}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 12]`.

fallback_hex: `558bec8b450853568b88a8440000e96eeef8ff`

## Record 2822

R3 — wmpvis.dll. Addresses: `{"rva": 70778, "bridge_rva": 70664}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[14, "new_changes", 13]`.

fallback_hex: `9c86fbc1c31086fb9de937eef8ff`

## Record 2827

R3 — acpi.sys. Addresses: `{"entry_rva": 9586, "guard_rva": 92176, "native_rva": 92304, "fallback_rva": 92331, "resume_rva": 9604}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[17, "sites", 0]`.

original_span: `8bd083e2fe0fbaea0183d200f00fb11175ee`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb3d`
native_hex: `8bd083e2fe0fbaea0183d200f00fb1110f85eaffffffe9d9bcfeff`

## Record 2828

R3 — acpi.sys. Addresses: `{"rva": 9586}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r3/PE/build.json`; JSON path `[17, "new_changes", 0]`.

fallback_hex: `9cfa8b0189c283e2fe0fbaea0183d20052871189d05a39c0529c5a81e2fffdfffff644240502740681ca00020000895424045a9de9a0bcfeff`

## Record 2878

R3 — ctndw.vxd. Addresses: `{"offset": "0x5b00"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[19, "sites", 0]`.

instruction: `bswap eax`

## Record 2879

R3 — ctndw.vxd. Addresses: `{"offset": "0x6aac"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[19, "sites", 1]`.

instruction: `bswap eax`

## Record 2880

R3 — ctndw.vxd. Addresses: `{"offset": "0x6efa"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[19, "sites", 2]`.

instruction: `bswap eax`

## Record 2881

R3 — t20n3.vxd. Addresses: `{"offset": "0x24d0"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[20, "sites", 0]`.

instruction: `bswap eax`

## Record 2882

R3 — t20n3.vxd. Addresses: `{"offset": "0x24e4"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[20, "sites", 1]`.

instruction: `bswap eax`

## Record 2883

R3 — t20n3.vxd. Addresses: `{"offset": "0x2b06"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[20, "sites", 2]`.

instruction: `bswap eax`

## Record 2884

R3 — t20n3.vxd. Addresses: `{"offset": "0x2fdc"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[20, "sites", 3]`.

instruction: `bswap eax`

## Record 2885

R3 — t30n3.vxd. Addresses: `{"offset": "0x2430"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[21, "sites", 0]`.

instruction: `bswap eax`

## Record 2886

R3 — t30n3.vxd. Addresses: `{"offset": "0x2444"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[21, "sites", 1]`.

instruction: `bswap eax`

## Record 2887

R3 — t30n3.vxd. Addresses: `{"offset": "0x2a66"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[21, "sites", 2]`.

instruction: `bswap eax`

## Record 2888

R3 — t30n3.vxd. Addresses: `{"offset": "0x2f3c"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[21, "sites", 3]`.

instruction: `bswap eax`

## Record 2889

R3 — not identified in this record. Addresses: `{"offset": "0x11e6"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[22, "sites", 0]`.

instruction: `bswap esp`

## Record 2890

R3 — diskvsd.vxd. Addresses: `{"offset": "0x294"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[23, "sites", 0]`.

instruction: `bswap eax`

## Record 2891

R3 — diskvsd.vxd. Addresses: `{"offset": "0x29e"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[23, "sites", 1]`.

instruction: `bswap ecx`

## Record 2892

R3 — diskvsd.vxd. Addresses: `{"offset": "0x6be"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[23, "sites", 2]`.

instruction: `bswap ecx`

## Record 2893

R3 — diskvsd.vxd. Addresses: `{"offset": "0x6c9"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[23, "sites", 3]`.

instruction: `bswap ecx`

## Record 2894

R3 — ntkern.vxd. Addresses: `{"offset": "0xf32b"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[24, "sites", 0]`.

instruction: `bswap eax`

## Record 2895

R3 — ntkern.vxd. Addresses: `{"offset": "0xf332"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[24, "sites", 1]`.

instruction: `bswap edx`

## Record 2896

R3 — ntkern.vxd. Addresses: `{"offset": "0xf334"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[24, "sites", 2]`.

instruction: `bswap eax`

## Record 2897

R3 — unimodem.vxd. Addresses: `{"offset": "0x3df"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[25, "sites", 0]`.

instruction: `bswap ebp`

## Record 2898

R3 — vpicd.vxd. Addresses: `{"offset": "0xb02"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[26, "sites", 0]`.

instruction: `bswap ebp`

## Record 2899

R3 — vpicd.vxd. Addresses: `{"offset": "0xdb4"}`. Segment: None; object: 1.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[26, "sites", 1]`.

instruction: `bswap ebp`

## Record 2900

R3 — vtdapi.vxd. Addresses: `{"offset": "0x1ec"}`. Segment: None; object: 3.
Evidence: `history/386-direct-kernel-lab/r3/VxD-control-flow.json`; JSON path `[27, "sites", 0]`.

instruction: `bswap ebp`

## Record 2903

R4 — acpi.sys. Addresses: `{"head": 1514, "entry_rva": 1514, "guard_rva": 95936, "native_rva": 96064, "fallback_rva": 96074, "native_resume_rva": 1519, "resume_rva": 1538}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[2, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9586601008945fcff15885e01003945fc75e8`
fallback_hex: `9cfab9586601008b0189c209daf009198945fc9d3945fce99c8efeff`
body: `pushfd;cli;mov ecx,91736;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9a58efeff`

## Record 2904

R4 — ks.sys. Addresses: `{"head": 13814, "entry_rva": 13814, "guard_rva": 113808, "native_rva": 113936, "fallback_rva": 113946, "native_resume_rva": 13819, "resume_rva": 13838}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 0]`.

operation: `LOCK SUB`
original_span: `8b2b8bd555`
original_loop: `8b2b8bd5552b51508bcbff15fc5a01008b4c24143be875e8`
fallback_hex: `9cfa8b2b8b5150f02913f7da01ea89e88b4c24189d39c5e9d878feff`
body: `pushfd;cli;mov ebp,[ebx];mov edx,[ecx+80];lock sub dword ptr [ebx],edx;neg edx;add edx,ebp;mov eax,ebp;mov ecx,[esp+0x18];popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b2b8bd555e9e178feff`

## Record 2905

R4 — ks.sys. Addresses: `{"head": 13850, "entry_rva": 13850, "guard_rva": 113984, "native_rva": 114112, "fallback_rva": 114122, "native_resume_rva": 13855, "resume_rva": 13874}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 1]`.

operation: `LOCK SUB`
original_span: `8b2b8bd555`
original_loop: `8b2b8bd5552b51608bcbff15fc5a01008b4c24143be875e8`
fallback_hex: `9cfa8b2b8b5160f02913f7da01ea89e88b4c24189d39c5e94c78feff`
body: `pushfd;cli;mov ebp,[ebx];mov edx,[ecx+96];lock sub dword ptr [ebx],edx;neg edx;add edx,ebp;mov eax,ebp;mov ecx,[esp+0x18];popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b2b8bd555e95578feff`

## Record 2906

R4 — ks.sys. Addresses: `{"head": 13888, "entry_rva": 13888, "guard_rva": 114160, "native_rva": 114288, "fallback_rva": 114298, "native_resume_rva": 13893, "resume_rva": 13911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 2]`.

operation: `LOCK SUB`
original_span: `8b2b8b4620`
original_loop: `8b2b8b46208bd5552b50248bcbff15fc5a01003be875e9`
fallback_hex: `9cfa8b2b8b46208b5024f02913f7da01ea89e889d99d39c5e9c077feff`
body: `pushfd;cli;mov ebp,[ebx];mov eax,[esi+0x20];mov edx,[eax+36];lock sub dword ptr [ebx],edx;neg edx;add edx,ebp;mov eax,ebp;mov ecx,ebx;popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b2b8b4620e9cb77feff`

## Record 2907

R4 — ks.sys. Addresses: `{"head": 13927, "entry_rva": 13927, "guard_rva": 114336, "native_rva": 114464, "fallback_rva": 114474, "native_resume_rva": 13932, "resume_rva": 13950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 3]`.

operation: `LOCK SUB`
original_span: `8b2b8b4620`
original_loop: `8b2b8b46208bd5552b50208bcbff15fc5a01003be875e9`
fallback_hex: `9cfa8b2b8b46208b5020f02913f7da01ea89e889d99d39c5e93777feff`
body: `pushfd;cli;mov ebp,[ebx];mov eax,[esi+0x20];mov edx,[eax+32];lock sub dword ptr [ebx],edx;neg edx;add edx,ebp;mov eax,ebp;mov ecx,ebx;popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b2b8b4620e94277feff`

## Record 2908

R4 — ks.sys. Addresses: `{"head": 17271, "entry_rva": 17271, "guard_rva": 114512, "native_rva": 114640, "fallback_rva": 114651, "native_resume_rva": 17277, "resume_rva": 17291}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 4]`.

operation: `LOCK ADD`
original_span: `8b2b8bcb8bd5`
original_loop: `8b2b8bcb8bd555035730ff15fc5a01003be875ec`
fallback_hex: `9cfa8b2b8b5730f0011301ea89e889d99d39c5e99883feff`
body: `pushfd;cli;mov ebp,[ebx];mov edx,[edi+0x30];lock add dword ptr [ebx],edx;add edx,ebp;mov eax,ebp;mov ecx,ebx;popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b2b8bcb8bd5e9a283feff`

## Record 2909

R4 — ks.sys. Addresses: `{"head": 17303, "entry_rva": 17303, "guard_rva": 114688, "native_rva": 114816, "fallback_rva": 114827, "native_resume_rva": 17309, "resume_rva": 17323}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 5]`.

operation: `LOCK ADD`
original_span: `8b2b8bcb8bd5`
original_loop: `8b2b8bcb8bd555035730ff15fc5a01003be875ec`
fallback_hex: `9cfa8b2b8b5730f0011301ea89e889d99d39c5e90883feff`
body: `pushfd;cli;mov ebp,[ebx];mov edx,[edi+0x30];lock add dword ptr [ebx],edx;add edx,ebp;mov eax,ebp;mov ecx,ebx;popfd;cmp ebp,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b2b8bcb8bd5e91283feff`

## Record 2910

R4 — ks.sys. Addresses: `{"head": 19498, "entry_rva": 19498, "guard_rva": 114864, "native_rva": 114992, "fallback_rva": 115003, "native_resume_rva": 19504, "resume_rva": 19514}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 6]`.

operation: `LOCK SUB`
original_span: `8b338bcb8bd6`
original_loop: `8b338bcb8bd6562b5510ffd73bf075f0`
fallback_hex: `9cfa8b338b5510f02913f7da01f289f089d99d39c6e9e58afeff`
body: `pushfd;cli;mov esi,[ebx];mov edx,[ebp+16];lock sub dword ptr [ebx],edx;neg edx;add edx,esi;mov eax,esi;mov ecx,ebx;popfd;cmp esi,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b338bcb8bd6e9f58afeff`

## Record 2911

R4 — ks.sys. Addresses: `{"head": 19535, "entry_rva": 19535, "guard_rva": 115040, "native_rva": 115168, "fallback_rva": 115179, "native_resume_rva": 19541, "resume_rva": 19551}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[3, "sites", 7]`.

operation: `LOCK SUB`
original_span: `8b338bcb8bd6`
original_loop: `8b338bcb8bd6562b5514ffd73bf075f0`
fallback_hex: `9cfa8b338b5514f02913f7da01f289f089d99d39c6e95a8afeff`
body: `pushfd;cli;mov esi,[ebx];mov edx,[ebp+20];lock sub dword ptr [ebx],edx;neg edx;add edx,esi;mov eax,esi;mov ecx,ebx;popfd;cmp esi,eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b338bcb8bd6e96a8afeff`

## Record 2912

R4 — nic1394.sys. Addresses: `{"head": 25978, "entry_rva": 25978, "guard_rva": 53104, "native_rva": 53232, "fallback_rva": 53243, "native_resume_rva": 25984, "resume_rva": 25999}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[4, "sites", 0]`.

operation: `LOCK OR`
original_span: `8b378bcf8bd6`
original_loop: `8b378bcf8bd6560b542414ff15a8ab01003bc675eb`
fallback_hex: `9cfa8b378b542414f0091709f289f089f99d39f0e97b95ffff`
body: `pushfd;cli;mov esi,[edi];mov edx,[esp+0x14];lock or dword ptr [edi],edx;or edx,esi;mov eax,esi;mov ecx,edi;popfd;cmp eax,esi`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b378bcf8bd6e98595ffff`

## Record 2913

R4 — nic1394.sys. Addresses: `{"head": 26017, "entry_rva": 26017, "guard_rva": 53280, "native_rva": 53408, "fallback_rva": 53419, "native_resume_rva": 26023, "resume_rva": 26036}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/build.json`; JSON path `[4, "sites", 1]`.

operation: `LOCK AND`
original_span: `8b378bcf8bd6`
original_loop: `8b378bcf8bd65623d3ff15a8ab01003bc675ed`
fallback_hex: `9cfa8b37f0211f89f221da89f089f99d39f0e9f294ffff`
body: `pushfd;cli;mov esi,[edi];lock and dword ptr [edi],ebx;mov edx,esi;and edx,ebx;mov eax,esi;mov ecx,edi;popfd;cmp eax,esi`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b378bcf8bd6e9fc94ffff`

## Record 2916

R4 — acpi.sys. Addresses: `{"head": "0x5ea", "CAS_call": "0x5f7"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 2]`.

operation: `LOCK OR`

## Record 2917

R4 — ks.sys. Addresses: `{"head": "0x35f6", "CAS_call": "0x3600"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 3]`.

operation: `LOCK SUB`

## Record 2918

R4 — ks.sys. Addresses: `{"head": "0x361a", "CAS_call": "0x3624"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 4]`.

operation: `LOCK SUB`

## Record 2919

R4 — ks.sys. Addresses: `{"head": "0x3640", "CAS_call": "0x364d"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 5]`.

operation: `LOCK SUB`

## Record 2920

R4 — ks.sys. Addresses: `{"head": "0x3667", "CAS_call": "0x3674"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 6]`.

operation: `LOCK SUB`

## Record 2921

R4 — ks.sys. Addresses: `{"head": "0x4377", "CAS_call": "0x4381"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 7]`.

operation: `LOCK ADD`

## Record 2922

R4 — ks.sys. Addresses: `{"head": "0x4397", "CAS_call": "0x43a1"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 8]`.

operation: `LOCK ADD`

## Record 2923

R4 — ks.sys. Addresses: `{"head": "0x4c2a", "CAS_call": "0x4c34"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 9]`.

operation: `LOCK SUB`

## Record 2924

R4 — ks.sys. Addresses: `{"head": "0x4c4f", "CAS_call": "0x4c59"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 10]`.

operation: `LOCK SUB`

## Record 2925

R4 — nic1394.sys. Addresses: `{"head": "0x657a", "CAS_call": "0x6585"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 11]`.

operation: `LOCK OR`

## Record 2926

R4 — nic1394.sys. Addresses: `{"head": "0x65a1", "CAS_call": "0x65aa"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/instruction-counts.json`; JSON path `["sites", 12]`.

operation: `LOCK AND`

## Record 2929

R4 — acpi.sys. Addresses: `{"head": "0x5ea"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 2]`.

operation: `LOCK OR`

## Record 2930

R4 — ks.sys. Addresses: `{"head": "0x35f6"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 3]`.

operation: `LOCK SUB`

## Record 2931

R4 — ks.sys. Addresses: `{"head": "0x361a"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 4]`.

operation: `LOCK SUB`

## Record 2932

R4 — ks.sys. Addresses: `{"head": "0x3640"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 5]`.

operation: `LOCK SUB`

## Record 2933

R4 — ks.sys. Addresses: `{"head": "0x3667"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 6]`.

operation: `LOCK SUB`

## Record 2934

R4 — ks.sys. Addresses: `{"head": "0x4377"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 7]`.

operation: `LOCK ADD`

## Record 2935

R4 — ks.sys. Addresses: `{"head": "0x4397"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 8]`.

operation: `LOCK ADD`

## Record 2936

R4 — ks.sys. Addresses: `{"head": "0x4c2a"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 9]`.

operation: `LOCK SUB`

## Record 2937

R4 — ks.sys. Addresses: `{"head": "0x4c4f"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 10]`.

operation: `LOCK SUB`

## Record 2938

R4 — nic1394.sys. Addresses: `{"head": "0x657a"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 11]`.

operation: `LOCK OR`

## Record 2939

R4 — nic1394.sys. Addresses: `{"head": "0x65a1"}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r4/tests.json`; JSON path `["loops", 12]`.

operation: `LOCK AND`

## Record 2940

R5 — rt.sys. Addresses: `{"head": 4124, "CAS": 4148, "entry_rva": 4124, "guard_rva": 23808, "native_rva": 23936, "fallback_rva": 23946, "resume_rva": 4176, "native_resume_rva": 4129}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r5/build.json`; JSON path `[0, "sites", 0]`.

operation: `conditional protected XCHG`
original_span: `a150370100`
fallback_hex: `9cf6442401027531fa8b0d50370100894dfc8b018945f8ba543701003b02740b8b0239c8740b89018945f889c8870289c89d39c8e98db2ffff9da1503701008945fc8b08894df88b45f88b4dfcba543701009cfa3b027504890aeb028b02529c5a81e2fffdfffff644240502740681ca00020000895424045a9d750289c88b0d5037010039c80f843ab2ffff8b15543701008911eba4e92bb2ffff`
body: `pushfd;test byte ptr [esp+1],2;jnz generic;cli;mov ecx,[0x13750];mov [ebp-4],ecx;mov eax,[ecx];mov [ebp-8],eax;mov edx,0x13754;cmp eax,[edx];je store;mov eax,[edx];cmp eax,ecx;je done;mov [ecx],eax;mov [ebp-8],eax;store:mov eax,ecx;xchg [edx],eax;mov eax,ecx;done:popfd;cmp eax,ecx;jmp 0x1050;generic:popfd;retry:mov eax,[0x13750];mov [ebp-4],eax;mov ecx,[eax];mov [ebp-8],ecx;mov eax,[ebp-8];mov ecx,[ebp-4];mov edx,0x13754;pushfd;cli;cmp eax,[edx];jne emu_failure;mov [edx],ecx;jmp emu_flags;emu_failure:mov eax,[edx];emu_flags:push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;jne observed;mov eax,ecx;observed:mov ecx,[0x13750];cmp eax,ecx;je 0x1050;mov edx,[0x13754];mov [ecx],edx;jmp retry`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `a150370100e997b2ffff`

## Record 2941

R5 — rt.sys. Addresses: `{"head": 4638, "CAS": 4658, "entry_rva": 4638, "guard_rva": 24112, "native_rva": 24240, "fallback_rva": 24251, "resume_rva": 4674, "native_resume_rva": 4644}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r5/build.json`; JSON path `[0, "sites", 1]`.

operation: `conditional protected LOCK INC`
original_span: `8d7701897dfc`
fallback_hex: `9cf6442401027533fa8d7701897dfc8975f8ba283701008b0239f8740f39f0741089c78d7701897dfc8975f8f0ff0289f089f19d39c6e94cb3ffff9d8d7701897dfc8975f88b45fc8b4df8ba283701009cfa3b027504890aeb028b02529c5a81e2fffdfffff644240502740681ca00020000895424045a9d750289c839c60f8403b3ffff89c7ebb4e9fab2ffff`
body: `pushfd;test byte ptr [esp+1],2;jnz generic;cli;lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;mov edx,0x13728;mov eax,[edx];cmp eax,edi;je advance;cmp eax,esi;je done;mov edi,eax;lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;advance:lock inc dword ptr [edx];mov eax,esi;done:mov ecx,esi;popfd;cmp esi,eax;jmp 0x1242;generic:popfd;retry:lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;mov eax,[ebp-4];mov ecx,[ebp-8];mov edx,0x13728;pushfd;cli;cmp eax,[edx];jne emu_failure;mov [edx],ecx;jmp emu_flags;emu_failure:mov eax,[edx];emu_flags:push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;jne observed;mov eax,ecx;observed:cmp esi,eax;je 0x1242;mov edi,eax;jmp retry`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8d7701897dfce969b3ffff`

## Record 2942

R5 — rt.sys. Addresses: `{"head": 7819, "CAS": 7830, "entry_rva": 7819, "guard_rva": 24400, "native_rva": 24528, "fallback_rva": 24539, "resume_rva": 7860, "native_resume_rva": 7825}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r5/build.json`; JSON path `[0, "sites", 2]`.

operation: `conditional protected XCHG`
original_span: `8b45fc8b4df8`
fallback_hex: `9cf644240102752cfaba543701008b023b45fc740985c0740989c68945fc31c9870ab900000000b8000000009d85c0e9a5beffff9d8b45fc8b4df8ba543701009cfa3b027504890aeb028b02529c5a81e2fffdfffff644240502740681ca00020000895424045a9d750289c885c00f8465beffff8b35543701008975fc85f675b4e94ebeffffe94ebeffff`
body: `pushfd;test byte ptr [esp+1],2;jnz generic;cli;mov edx,0x13754;mov eax,[edx];cmp eax,[ebp-4];je exchange;test eax,eax;jz done;mov esi,eax;mov [ebp-4],eax;exchange:xor ecx,ecx;xchg [edx],ecx;done:mov ecx,0;mov eax,0;popfd;test eax,eax;jmp 0x1eb4;generic:popfd;retry:mov eax,[ebp-4];mov ecx,[ebp-8];mov edx,0x13754;pushfd;cli;cmp eax,[edx];jne emu_failure;mov [edx],ecx;jmp emu_flags;emu_failure:mov eax,[edx];emu_flags:push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;jne observed;mov eax,ecx;observed:test eax,eax;je 0x1eb4;mov esi,[0x13754];mov [ebp-4],esi;test esi,esi;jne retry;jmp 0x1eaf`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2d`
native_hex: `8b45fc8b4df8e9b6beffff`

## Record 2943

R5 — rt.sys. Addresses: `{"head": 10142, "CAS": 10142, "entry_rva": 10142, "guard_rva": 24688, "native_rva": 24816, "fallback_rva": 24828, "resume_rva": 10149, "native_resume_rva": 10149}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r5/build.json`; JSON path `[0, "sites", 3]`.

operation: `protected CMP/JNE/XCHG conditional fallback`
original_span: `f00fb10a8b5508`
fallback_hex: `9cfa3b02750851870a89c859eb028b02529c5a81e2fffdfffff644240502740681ca00020000895424045a9d8b5508e975c6ffff`
body: `pushfd;cli;cmp eax,[edx];jne failure;push ecx;xchg [edx],ecx;mov eax,ecx;pop ecx;jmp finished;failure:mov eax,[edx];finished:push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd;mov edx,[ebp+8]`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2e`
native_hex: `f00fb10a8b5508e9a9c6ffff`

## Record 3556

R5 — VGA.DRV. Addresses: `{"offset": "0x793"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 3557

R5 — VGA.DRV. Addresses: `{"offset": "0x7ec"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3558

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3559

R5 — VGA.DRV. Addresses: `{"offset": "0x7ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3560

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3561

R5 — VGA.DRV. Addresses: `{"offset": "0x7f0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3562

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3563

R5 — VGA.DRV. Addresses: `{"offset": "0x7f2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3564

R5 — VGA.DRV. Addresses: `{"offset": "0x7f4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3565

R5 — VGA.DRV. Addresses: `{"offset": "0x7f6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3566

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3567

R5 — VGA.DRV. Addresses: `{"offset": "0x7f8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3568

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3569

R5 — VGA.DRV. Addresses: `{"offset": "0x7fa"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3570

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3571

R5 — VGA.DRV. Addresses: `{"offset": "0x7fc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3572

R5 — VGA.DRV. Addresses: `{"offset": "0x7fe"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3573

R5 — VGA.DRV. Addresses: `{"offset": "0x84d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3574

R5 — VGA.DRV. Addresses: `{"offset": "0x864"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3575

R5 — VGA.DRV. Addresses: `{"offset": "0x924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3576

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3577

R5 — VGA.DRV. Addresses: `{"offset": "0x926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3578

R5 — VGA.DRV. Addresses: `{"offset": "0x92a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3579

R5 — VGA.DRV. Addresses: `{"offset": "0xb8c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3580

R5 — VGA.DRV. Addresses: `{"offset": "0xb90"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3581

R5 — VGA.DRV. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3582

R5 — VGA.DRV. Addresses: `{"offset": "0xc23"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3583

R5 — VGA.DRV. Addresses: `{"offset": "0xbb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3584

R5 — VGA.DRV. Addresses: `{"offset": "0xc34"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3585

R5 — VGA.DRV. Addresses: `{"offset": "0xc8e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3586

R5 — VGA.DRV. Addresses: `{"offset": "0xc99"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3587

R5 — VGA.DRV. Addresses: `{"offset": "0xc7c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3588

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3589

R5 — VGA.DRV. Addresses: `{"offset": "0xeb9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3590

R5 — VGA.DRV. Addresses: `{"offset": "0xed9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3591

R5 — VGA.DRV. Addresses: `{"offset": "0xede"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3592

R5 — VGA.DRV. Addresses: `{"offset": "0x1177"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3593

R5 — VGA.DRV. Addresses: `{"offset": "0x118f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3594

R5 — VGA.DRV. Addresses: `{"offset": "0x1165"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3595

R5 — VGA.DRV. Addresses: `{"offset": "0x11f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 3596

R5 — VGA.DRV. Addresses: `{"offset": "0x13d1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3597

R5 — VGA.DRV. Addresses: `{"offset": "0x14d5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3598

R5 — VGA.DRV. Addresses: `{"offset": "0x1476"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3599

R5 — VGA.DRV. Addresses: `{"offset": "0x141b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3600

R5 — VGA.DRV. Addresses: `{"offset": "0x1841"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3601

R5 — VGA.DRV. Addresses: `{"offset": "0x1845"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3602

R5 — VGA.DRV. Addresses: `{"offset": "0x184d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3603

R5 — VGA.DRV. Addresses: `{"offset": "0x184f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3604

R5 — VGA.DRV. Addresses: `{"offset": "0x189b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3605

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3606

R5 — VGA.DRV. Addresses: `{"offset": "0x189f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3607

R5 — VGA.DRV. Addresses: `{"offset": "0x18a1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3608

R5 — VGA.DRV. Addresses: `{"offset": "0x18a4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3609

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3610

R5 — VGA.DRV. Addresses: `{"offset": "0x18a6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3611

R5 — VGA.DRV. Addresses: `{"offset": "0x18a8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3612

R5 — VGA.DRV. Addresses: `{"offset": "0x1924"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3613

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3614

R5 — VGA.DRV. Addresses: `{"offset": "0x1926"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3615

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3616

R5 — VGA.DRV. Addresses: `{"offset": "0x1928"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3617

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3618

R5 — VGA.DRV. Addresses: `{"offset": "0x192a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3619

R5 — VGA.DRV. Addresses: `{"offset": "0x192c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3620

R5 — VGA.DRV. Addresses: `{"offset": "0x19a0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3621

R5 — VGA.DRV. Addresses: `{"offset": "0x19a2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3622

R5 — VGA.DRV. Addresses: `{"offset": "0x1a02"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3623

R5 — VGA.DRV. Addresses: `{"offset": "0x1a04"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3624

R5 — VGA.DRV. Addresses: `{"offset": "0x1a22"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3625

R5 — VGA.DRV. Addresses: `{"offset": "0x2893"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3626

R5 — VGA.DRV. Addresses: `{"offset": "0x9d8"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3627

R5 — VGA.DRV. Addresses: `{"offset": "0x9dd"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3628

R5 — VGA.DRV. Addresses: `{"offset": "0xbb6"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3629

R5 — VGA.DRV. Addresses: `{"offset": "0xbbb"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3630

R5 — VGA.DRV. Addresses: `{"offset": "0xca3"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3631

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3632

R5 — VGA.DRV. Addresses: `{"offset": "0xca7"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3633

R5 — VGA.DRV. Addresses: `{"offset": "0xca9"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3634

R5 — VGA.DRV. Addresses: `{"offset": "0x9a"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3635

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3636

R5 — VGA.DRV. Addresses: `{"offset": "0x9c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3637

R5 — VGA.DRV. Addresses: `{"offset": "0x9e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3638

R5 — VGA.DRV. Addresses: `{"offset": "0x282"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3639

R5 — VGA.DRV. Addresses: `{"offset": "0x284"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 40]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3640

R5 — VGA.DRV. Addresses: `{"offset": "0x39c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 41]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3641

R5 — VGA.DRV. Addresses: `{"offset": "0x39e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3642

R5 — VGA.DRV. Addresses: `{"offset": "0x3ab"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 42]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3643

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3644

R5 — VGA.DRV. Addresses: `{"offset": "0x3ad"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 43]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3645

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3646

R5 — VGA.DRV. Addresses: `{"offset": "0x3af"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3647

R5 — VGA.DRV. Addresses: `{"offset": "0x3b1"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3648

R5 — VGA.DRV. Addresses: `{"offset": "0x3dc"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3649

R5 — VGA.DRV. Addresses: `{"offset": "0x3ea"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3650

R5 — VGA.DRV. Addresses: `{"offset": "0x40e"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3651

R5 — VGA.DRV. Addresses: `{"offset": "0x41c"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3652

R5 — VGA.DRV. Addresses: `{"offset": "0x43b"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 47]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3653

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3654

R5 — VGA.DRV. Addresses: `{"offset": "0x43d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 48]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3655

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3656

R5 — VGA.DRV. Addresses: `{"offset": "0x43f"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3657

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3658

R5 — VGA.DRV. Addresses: `{"offset": "0x441"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 50]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3659

R5 — VGA.DRV. Addresses: `{"offset": "0x443"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3660

R5 — VGA.DRV. Addresses: `{"offset": "0x461"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 51]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3661

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3662

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 51, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3663

R5 — VGA.DRV. Addresses: `{"offset": "0x463"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 52]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3664

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3665

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 52, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3666

R5 — VGA.DRV. Addresses: `{"offset": "0x465"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 53]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3667

R5 — VGA.DRV. Addresses: `{"offset": "0x46d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3668

R5 — VGA.DRV. Addresses: `{"offset": "0x47d"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 53, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3669

R5 — VGA.DRV. Addresses: `{"offset": "0x472"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 54]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3670

R5 — VGA.DRV. Addresses: `{"offset": "0x476"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3671

R5 — VGA.DRV. Addresses: `{"offset": "0x471"}`. Segment: 5; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 3672

R5 — VGA.DRV. Addresses: `{"offset": "0x1db"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 55]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3673

R5 — VGA.DRV. Addresses: `{"offset": "0x92e"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3674

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3675

R5 — VGA.DRV. Addresses: `{"offset": "0x930"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3676

R5 — VGA.DRV. Addresses: `{"offset": "0x932"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3677

R5 — VGA.DRV. Addresses: `{"offset": "0x957"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3678

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3679

R5 — VGA.DRV. Addresses: `{"offset": "0x959"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 59]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3680

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3681

R5 — VGA.DRV. Addresses: `{"offset": "0x95b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 60]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3682

R5 — VGA.DRV. Addresses: `{"offset": "0x95d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3683

R5 — VGA.DRV. Addresses: `{"offset": "0x1c1"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 61]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3684

R5 — VGA.DRV. Addresses: `{"offset": "0x1d4"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3685

R5 — VGA.DRV. Addresses: `{"offset": "0x1ae"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3686

R5 — VGA.DRV. Addresses: `{"offset": "0x1b0"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3687

R5 — VGA.DRV. Addresses: `{"offset": "0x27d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 64]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3688

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3689

R5 — VGA.DRV. Addresses: `{"offset": "0x27f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 65]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3690

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3691

R5 — VGA.DRV. Addresses: `{"offset": "0x281"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 66]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3692

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3693

R5 — VGA.DRV. Addresses: `{"offset": "0x283"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3694

R5 — VGA.DRV. Addresses: `{"offset": "0x285"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3695

R5 — VGA.DRV. Addresses: `{"offset": "0x28b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 68]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3696

R5 — VGA.DRV. Addresses: `{"offset": "0x28d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3697

R5 — VGA.DRV. Addresses: `{"offset": "0x35a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3698

R5 — VGA.DRV. Addresses: `{"offset": "0x517"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 70]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3699

R5 — VGA.DRV. Addresses: `{"offset": "0x519"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3700

R5 — VGA.DRV. Addresses: `{"offset": "0x1008"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 71]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3701

R5 — VGA.DRV. Addresses: `{"offset": "0x165b"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 72]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3702

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3703

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3704

R5 — VGA.DRV. Addresses: `{"offset": "0x166c"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 73]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3705

R5 — VGA.DRV. Addresses: `{"offset": "0x16a6"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3706

R5 — VGA.DRV. Addresses: `{"offset": "0x16c5"}`. Segment: 9; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[4, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3707

R5 — vga.drv. Addresses: `{"offset": "0x777"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`

## Record 3708

R5 — vga.drv. Addresses: `{"offset": "0x7d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3709

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3710

R5 — vga.drv. Addresses: `{"offset": "0x7d2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3711

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3712

R5 — vga.drv. Addresses: `{"offset": "0x7d4"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3713

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3714

R5 — vga.drv. Addresses: `{"offset": "0x7d6"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 4]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 3715

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 3716

R5 — vga.drv. Addresses: `{"offset": "0x7da"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3717

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3718

R5 — vga.drv. Addresses: `{"offset": "0x7dc"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3719

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3720

R5 — vga.drv. Addresses: `{"offset": "0x7de"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3721

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3722

R5 — vga.drv. Addresses: `{"offset": "0x7e0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 8]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3723

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3724

R5 — vga.drv. Addresses: `{"offset": "0x831"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 9]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3725

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 3726

R5 — vga.drv. Addresses: `{"offset": "0x908"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3727

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3728

R5 — vga.drv. Addresses: `{"offset": "0x90a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 11]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3729

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 3730

R5 — vga.drv. Addresses: `{"offset": "0xb62"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3731

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 3732

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 3733

R5 — vga.drv. Addresses: `{"offset": "0xbf9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3734

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 3735

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 3736

R5 — vga.drv. Addresses: `{"offset": "0xc64"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 14]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3737

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 3738

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 3739

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 14, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 3740

R5 — vga.drv. Addresses: `{"offset": "0xe93"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 15]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3741

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 3742

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 3743

R5 — vga.drv. Addresses: `{"offset": "0x1151"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 16]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3744

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 3745

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 3746

R5 — vga.drv. Addresses: `{"offset": "0x11cd"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 17]`.

instruction: `shl ah, 1`
bytes: `d0e4`

## Record 3747

R5 — vga.drv. Addresses: `{"offset": "0x13ad"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 18]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3748

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 3749

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 18, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 3750

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 18, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 3751

R5 — vga.drv. Addresses: `{"offset": "0x180f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 19]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3752

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 3753

R5 — vga.drv. Addresses: `{"offset": "0x181b"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 20]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3754

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 3755

R5 — vga.drv. Addresses: `{"offset": "0x1869"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 21]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 3756

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3757

R5 — vga.drv. Addresses: `{"offset": "0x186d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 22]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3758

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 3759

R5 — vga.drv. Addresses: `{"offset": "0x1872"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 23]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3760

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3761

R5 — vga.drv. Addresses: `{"offset": "0x1874"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 24]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3762

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3763

R5 — vga.drv. Addresses: `{"offset": "0x18f1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3764

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3765

R5 — vga.drv. Addresses: `{"offset": "0x18f3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3766

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3767

R5 — vga.drv. Addresses: `{"offset": "0x18f5"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 27]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3768

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3769

R5 — vga.drv. Addresses: `{"offset": "0x18f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 28]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 3770

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 3771

R5 — vga.drv. Addresses: `{"offset": "0x196c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 29]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3772

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3773

R5 — vga.drv. Addresses: `{"offset": "0x19ce"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 30]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3774

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3775

R5 — vga.drv. Addresses: `{"offset": "0x19ee"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`

## Record 3776

R5 — vga.drv. Addresses: `{"offset": "0x28c8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3777

R5 — vga.drv. Addresses: `{"offset": "0xa4f"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3778

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 3779

R5 — vga.drv. Addresses: `{"offset": "0xc2d"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 34]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3780

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3781

R5 — vga.drv. Addresses: `{"offset": "0xd1a"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 35]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3782

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3783

R5 — vga.drv. Addresses: `{"offset": "0xd1e"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 36]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3784

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 3785

R5 — vga.drv. Addresses: `{"offset": "0x1d8"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 37]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3786

R5 — vga.drv. Addresses: `{"offset": "0x92a"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 38]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3787

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3788

R5 — vga.drv. Addresses: `{"offset": "0x92c"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 39]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3789

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 3790

R5 — vga.drv. Addresses: `{"offset": "0x953"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 40]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3791

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3792

R5 — vga.drv. Addresses: `{"offset": "0x955"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 41]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3793

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3794

R5 — vga.drv. Addresses: `{"offset": "0x957"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3795

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 3796

R5 — vga.drv. Addresses: `{"offset": "0x1bf"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 43]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3797

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 3798

R5 — vga.drv. Addresses: `{"offset": "0x1ac"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3799

R5 — vga.drv. Addresses: `{"offset": "0x1ae"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 45]`.

instruction: `shl di, 1`
bytes: `d1e7`

## Record 3800

R5 — vga.drv. Addresses: `{"offset": "0x27b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 46]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3801

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3802

R5 — vga.drv. Addresses: `{"offset": "0x27d"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 47]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3803

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3804

R5 — vga.drv. Addresses: `{"offset": "0x27f"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 48]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 3805

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3806

R5 — vga.drv. Addresses: `{"offset": "0x281"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 49]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3807

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3808

R5 — vga.drv. Addresses: `{"offset": "0x289"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 50]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 3809

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 3810

R5 — vga.drv. Addresses: `{"offset": "0x358"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 51]`.

instruction: `shl al, 1`
bytes: `d0e0`

## Record 3811

R5 — vga.drv. Addresses: `{"offset": "0x515"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3812

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 3813

R5 — vga.drv. Addresses: `{"offset": "0x1001"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`

## Record 3814

R5 — vga.drv. Addresses: `{"offset": "0x1671"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3815

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3816

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 54, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3817

R5 — vga.drv. Addresses: `{"offset": "0x1682"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 55]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3818

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 3819

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 55, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 3820

R5 — vga.drv. Addresses: `{"offset": "0x99"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 56]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3821

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3822

R5 — vga.drv. Addresses: `{"offset": "0x9b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 57]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 3823

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 3824

R5 — vga.drv. Addresses: `{"offset": "0x27c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 58]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3825

R5 — vga.drv. Addresses: `{"offset": "0x27e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 59]`.

instruction: `shl si, 1`
bytes: `d1e6`

## Record 3826

R5 — vga.drv. Addresses: `{"offset": "0x395"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 60]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 3827

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 3828

R5 — vga.drv. Addresses: `{"offset": "0x3a4"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 61]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3829

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3830

R5 — vga.drv. Addresses: `{"offset": "0x3a6"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 62]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3831

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3832

R5 — vga.drv. Addresses: `{"offset": "0x3a8"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 63]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 3833

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 63, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 3834

R5 — vga.drv. Addresses: `{"offset": "0x3d5"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 64]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3835

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 64, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3836

R5 — vga.drv. Addresses: `{"offset": "0x407"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 65]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 3837

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 65, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 3838

R5 — vga.drv. Addresses: `{"offset": "0x434"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 66]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3839

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 66, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3840

R5 — vga.drv. Addresses: `{"offset": "0x436"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 67]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3841

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 67, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3842

R5 — vga.drv. Addresses: `{"offset": "0x438"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 68]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3843

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 68, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3844

R5 — vga.drv. Addresses: `{"offset": "0x43a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 69]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3845

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 69, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 3846

R5 — vga.drv. Addresses: `{"offset": "0x45a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 70]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3847

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 70, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3848

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 70, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3849

R5 — vga.drv. Addresses: `{"offset": "0x45c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 71]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3850

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 71, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3851

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 71, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3852

R5 — vga.drv. Addresses: `{"offset": "0x45e"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 72]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 3853

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 72, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 3854

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 72, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 3855

R5 — vga.drv. Addresses: `{"offset": "0x46b"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 73]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 3856

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 73, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 3857

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/analysis.json`; JSON path `[5, "sites", 73, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 4138

R5 — vga.drv. Addresses: `{"offset": "0x7d0", "file_offset": 3344}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 0]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4139

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 0, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4140

R5 — vga.drv. Addresses: `{"offset": "0x7d2", "file_offset": 3346}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 1]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4141

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 1, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4142

R5 — vga.drv. Addresses: `{"offset": "0x7d4", "file_offset": 3348}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 2]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4143

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 2, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4144

R5 — vga.drv. Addresses: `{"offset": "0x7d6", "file_offset": 3350}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 3]`.

instruction: `shl bh, 1`
bytes: `d0e7`
replacement: `00ff`
replacement_instruction: `add bh, bh`

## Record 4145

R5 — vga.drv. Addresses: `{"offset": "0x7d8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 3, "AF_proof", "kills", 0]`.

instruction: `sbb bh, bh`

## Record 4146

R5 — vga.drv. Addresses: `{"offset": "0x7da", "file_offset": 3354}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 4]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4147

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 4, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4148

R5 — vga.drv. Addresses: `{"offset": "0x7dc", "file_offset": 3356}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 5]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4149

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 5, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4150

R5 — vga.drv. Addresses: `{"offset": "0x7de", "file_offset": 3358}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 6]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4151

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 6, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4152

R5 — vga.drv. Addresses: `{"offset": "0x7e0", "file_offset": 3360}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 7]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4153

R5 — vga.drv. Addresses: `{"offset": "0x7e2"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 7, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4154

R5 — vga.drv. Addresses: `{"offset": "0x831", "file_offset": 3441}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 8]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4155

R5 — vga.drv. Addresses: `{"offset": "0x848"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 8, "AF_proof", "kills", 0]`.

instruction: `dec al`

## Record 4156

R5 — vga.drv. Addresses: `{"offset": "0x908", "file_offset": 3656}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 9]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4157

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 9, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 4158

R5 — vga.drv. Addresses: `{"offset": "0x90a", "file_offset": 3658}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 10]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4159

R5 — vga.drv. Addresses: `{"offset": "0x90e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 10, "AF_proof", "kills", 0]`.

instruction: `neg di`

## Record 4160

R5 — vga.drv. Addresses: `{"offset": "0xb62", "file_offset": 4258}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 11]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4161

R5 — vga.drv. Addresses: `{"offset": "0xb66"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 11, "AF_proof", "kills", 0]`.

instruction: `sub cx, cx`

## Record 4162

R5 — vga.drv. Addresses: `{"offset": "0xb3c"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 11, "AF_proof", "kills", 1]`.

instruction: `sub ax, dx`

## Record 4163

R5 — vga.drv. Addresses: `{"offset": "0xbf9", "file_offset": 4409}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 12]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4164

R5 — vga.drv. Addresses: `{"offset": "0xb8f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 12, "AF_proof", "kills", 0]`.

instruction: `sub bp, 2`

## Record 4165

R5 — vga.drv. Addresses: `{"offset": "0xc0a"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 12, "AF_proof", "kills", 1]`.

instruction: `add bx, dx`

## Record 4166

R5 — vga.drv. Addresses: `{"offset": "0xc64", "file_offset": 4516}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 13]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4167

R5 — vga.drv. Addresses: `{"offset": "0xc6f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 13, "AF_proof", "kills", 0]`.

instruction: `sub cl, 1`

## Record 4168

R5 — vga.drv. Addresses: `{"offset": "0xc52"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 13, "AF_proof", "kills", 1]`.

instruction: `add di, 0x50`

## Record 4169

R5 — vga.drv. Addresses: `{"offset": "0xc7f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 13, "AF_proof", "kills", 2]`.

instruction: `add di, 0x50`

## Record 4170

R5 — vga.drv. Addresses: `{"offset": "0xe93", "file_offset": 5075}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 14]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4171

R5 — vga.drv. Addresses: `{"offset": "0xeb3"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 14, "AF_proof", "kills", 0]`.

instruction: `dec cx`

## Record 4172

R5 — vga.drv. Addresses: `{"offset": "0xeb8"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 14, "AF_proof", "kills", 1]`.

instruction: `adc cl, cl`

## Record 4173

R5 — vga.drv. Addresses: `{"offset": "0x1151", "file_offset": 5777}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 15]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4174

R5 — vga.drv. Addresses: `{"offset": "0x1169"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 15, "AF_proof", "kills", 0]`.

instruction: `sub si, ax`

## Record 4175

R5 — vga.drv. Addresses: `{"offset": "0x113f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 15, "AF_proof", "kills", 1]`.

instruction: `inc bx`

## Record 4176

R5 — vga.drv. Addresses: `{"offset": "0x13ad", "file_offset": 6381}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 16]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4177

R5 — vga.drv. Addresses: `{"offset": "0x14b1"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 16, "AF_proof", "kills", 0]`.

instruction: `sub cx, word ptr [bp - 0x16]`

## Record 4178

R5 — vga.drv. Addresses: `{"offset": "0x1452"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 16, "AF_proof", "kills", 1]`.

instruction: `cmp ah, 0x30`

## Record 4179

R5 — vga.drv. Addresses: `{"offset": "0x13f7"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 16, "AF_proof", "kills", 2]`.

instruction: `add bx, bx`

## Record 4180

R5 — vga.drv. Addresses: `{"offset": "0x180f", "file_offset": 7503}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 17]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4181

R5 — vga.drv. Addresses: `{"offset": "0x1813"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 17, "AF_proof", "kills", 0]`.

instruction: `cmp word ptr [0], 0x300`

## Record 4182

R5 — vga.drv. Addresses: `{"offset": "0x181b", "file_offset": 7515}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 18]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4183

R5 — vga.drv. Addresses: `{"offset": "0x181d"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 18, "AF_proof", "kills", 0]`.

instruction: `add bx, 0x1e`

## Record 4184

R5 — vga.drv. Addresses: `{"offset": "0x1869", "file_offset": 7593}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 19]`.

instruction: `shl dx, 1`
bytes: `d1e2`
replacement: `01d2`
replacement_instruction: `add dx, dx`

## Record 4185

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 19, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 4186

R5 — vga.drv. Addresses: `{"offset": "0x186d", "file_offset": 7597}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 20]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4187

R5 — vga.drv. Addresses: `{"offset": "0x186f"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 20, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x1e`

## Record 4188

R5 — vga.drv. Addresses: `{"offset": "0x1872", "file_offset": 7602}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 21]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4189

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 21, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4190

R5 — vga.drv. Addresses: `{"offset": "0x1874", "file_offset": 7604}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 22]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4191

R5 — vga.drv. Addresses: `{"offset": "0x1876"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 22, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4192

R5 — vga.drv. Addresses: `{"offset": "0x18f1", "file_offset": 7729}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 23]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4193

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 23, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4194

R5 — vga.drv. Addresses: `{"offset": "0x18f3", "file_offset": 7731}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 24]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4195

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 24, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4196

R5 — vga.drv. Addresses: `{"offset": "0x18f5", "file_offset": 7733}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 25]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4197

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 25, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4198

R5 — vga.drv. Addresses: `{"offset": "0x18f7", "file_offset": 7735}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 26]`.

instruction: `shl dh, 1`
bytes: `d0e6`
replacement: `00f6`
replacement_instruction: `add dh, dh`

## Record 4199

R5 — vga.drv. Addresses: `{"offset": "0x18f9"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 26, "AF_proof", "kills", 0]`.

instruction: `sbb ax, ax`

## Record 4200

R5 — vga.drv. Addresses: `{"offset": "0x196c", "file_offset": 7852}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 27]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4201

R5 — vga.drv. Addresses: `{"offset": "0x196e"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 27, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4202

R5 — vga.drv. Addresses: `{"offset": "0x19ce", "file_offset": 7950}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 28]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4203

R5 — vga.drv. Addresses: `{"offset": "0x19d0"}`. Segment: 1; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 28, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4204

R5 — vga.drv. Addresses: `{"offset": "0xa4f", "file_offset": 16975}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 29]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4205

R5 — vga.drv. Addresses: `{"offset": "0xa54"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 29, "AF_proof", "kills", 0]`.

instruction: `add si, ax`

## Record 4206

R5 — vga.drv. Addresses: `{"offset": "0xc2d", "file_offset": 17453}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 30]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4207

R5 — vga.drv. Addresses: `{"offset": "0xc32"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 30, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4208

R5 — vga.drv. Addresses: `{"offset": "0xd1a", "file_offset": 17690}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 31]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4209

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 31, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4210

R5 — vga.drv. Addresses: `{"offset": "0xd1e", "file_offset": 17694}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 32]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4211

R5 — vga.drv. Addresses: `{"offset": "0xd20"}`. Segment: 2; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 32, "AF_proof", "kills", 0]`.

instruction: `add bx, ax`

## Record 4212

R5 — vga.drv. Addresses: `{"offset": "0x92a", "file_offset": 26666}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 33]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4213

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 33, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 4214

R5 — vga.drv. Addresses: `{"offset": "0x92c", "file_offset": 26668}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 34]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4215

R5 — vga.drv. Addresses: `{"offset": "0x92e"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 34, "AF_proof", "kills", 0]`.

instruction: `add ax, si`

## Record 4216

R5 — vga.drv. Addresses: `{"offset": "0x953", "file_offset": 26707}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 35]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4217

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 35, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4218

R5 — vga.drv. Addresses: `{"offset": "0x955", "file_offset": 26709}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 36]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4219

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 36, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4220

R5 — vga.drv. Addresses: `{"offset": "0x957", "file_offset": 26711}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 37]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4221

R5 — vga.drv. Addresses: `{"offset": "0x959"}`. Segment: 3; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 37, "AF_proof", "kills", 0]`.

instruction: `add ax, 0x2e`

## Record 4222

R5 — vga.drv. Addresses: `{"offset": "0x1bf", "file_offset": 29279}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 38]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4223

R5 — vga.drv. Addresses: `{"offset": "0x1d2"}`. Segment: 4; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 38, "AF_proof", "kills", 0]`.

instruction: `cmp bl, 1`

## Record 4224

R5 — vga.drv. Addresses: `{"offset": "0x27b", "file_offset": 30331}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 39]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4225

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 39, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4226

R5 — vga.drv. Addresses: `{"offset": "0x27d", "file_offset": 30333}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 40]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4227

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 40, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4228

R5 — vga.drv. Addresses: `{"offset": "0x27f", "file_offset": 30335}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 41]`.

instruction: `shl ax, 1`
bytes: `d1e0`
replacement: `01c0`
replacement_instruction: `add ax, ax`

## Record 4229

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 41, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4230

R5 — vga.drv. Addresses: `{"offset": "0x281", "file_offset": 30337}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 42]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4231

R5 — vga.drv. Addresses: `{"offset": "0x283"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 42, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4232

R5 — vga.drv. Addresses: `{"offset": "0x289", "file_offset": 30345}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 43]`.

instruction: `shl ah, 1`
bytes: `d0e4`
replacement: `00e4`
replacement_instruction: `add ah, ah`

## Record 4233

R5 — vga.drv. Addresses: `{"offset": "0x28b"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 43, "AF_proof", "kills", 0]`.

instruction: `sbb ah, ah`

## Record 4234

R5 — vga.drv. Addresses: `{"offset": "0x515", "file_offset": 30997}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 44]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4235

R5 — vga.drv. Addresses: `{"offset": "0x517"}`. Segment: 6; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 44, "AF_proof", "kills", 0]`.

instruction: `add di, word ptr [bp - 0x16]`

## Record 4236

R5 — vga.drv. Addresses: `{"offset": "0x1671", "file_offset": 37009}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 45]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4237

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 45, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 4238

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 45, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 4239

R5 — vga.drv. Addresses: `{"offset": "0x1682", "file_offset": 37026}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 46]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4240

R5 — vga.drv. Addresses: `{"offset": "0x16bc"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 46, "AF_proof", "kills", 0]`.

instruction: `sub ax, word ptr [bp - 0x2a]`

## Record 4241

R5 — vga.drv. Addresses: `{"offset": "0x16db"}`. Segment: 7; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 46, "AF_proof", "kills", 1]`.

instruction: `add si, ax`

## Record 4242

R5 — vga.drv. Addresses: `{"offset": "0x99", "file_offset": 39257}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 47]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4243

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 47, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 4244

R5 — vga.drv. Addresses: `{"offset": "0x9b", "file_offset": 39259}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 48]`.

instruction: `shl si, 1`
bytes: `d1e6`
replacement: `01f6`
replacement_instruction: `add si, si`

## Record 4245

R5 — vga.drv. Addresses: `{"offset": "0x9d"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 48, "AF_proof", "kills", 0]`.

instruction: `add si, 0`

## Record 4246

R5 — vga.drv. Addresses: `{"offset": "0x395", "file_offset": 40021}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 49]`.

instruction: `shl bl, 1`
bytes: `d0e3`
replacement: `00db`
replacement_instruction: `add bl, bl`

## Record 4247

R5 — vga.drv. Addresses: `{"offset": "0x397"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 49, "AF_proof", "kills", 0]`.

instruction: `inc bl`

## Record 4248

R5 — vga.drv. Addresses: `{"offset": "0x3a4", "file_offset": 40036}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 50]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4249

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 50, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4250

R5 — vga.drv. Addresses: `{"offset": "0x3a6", "file_offset": 40038}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 51]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4251

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 51, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4252

R5 — vga.drv. Addresses: `{"offset": "0x3a8", "file_offset": 40040}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 52]`.

instruction: `shl di, 1`
bytes: `d1e7`
replacement: `01ff`
replacement_instruction: `add di, di`

## Record 4253

R5 — vga.drv. Addresses: `{"offset": "0x3aa"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 52, "AF_proof", "kills", 0]`.

instruction: `cmp byte ptr [bp - 7], 4`

## Record 4254

R5 — vga.drv. Addresses: `{"offset": "0x3d5", "file_offset": 40085}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 53]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4255

R5 — vga.drv. Addresses: `{"offset": "0x3e3"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 53, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 4256

R5 — vga.drv. Addresses: `{"offset": "0x407", "file_offset": 40135}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 54]`.

instruction: `shl bx, 1`
bytes: `d1e3`
replacement: `01db`
replacement_instruction: `add bx, bx`

## Record 4257

R5 — vga.drv. Addresses: `{"offset": "0x415"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 54, "AF_proof", "kills", 0]`.

instruction: `sub si, bx`

## Record 4258

R5 — vga.drv. Addresses: `{"offset": "0x434", "file_offset": 40180}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 55]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4259

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 55, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4260

R5 — vga.drv. Addresses: `{"offset": "0x436", "file_offset": 40182}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 56]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4261

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 56, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4262

R5 — vga.drv. Addresses: `{"offset": "0x438", "file_offset": 40184}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 57]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4263

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 57, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4264

R5 — vga.drv. Addresses: `{"offset": "0x43a", "file_offset": 40186}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 58]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4265

R5 — vga.drv. Addresses: `{"offset": "0x43c"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 58, "AF_proof", "kills", 0]`.

instruction: `sbb al, al`

## Record 4266

R5 — vga.drv. Addresses: `{"offset": "0x45a", "file_offset": 40218}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 59]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4267

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 59, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4268

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 59, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4269

R5 — vga.drv. Addresses: `{"offset": "0x45c", "file_offset": 40220}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 60]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4270

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 60, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4271

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 60, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4272

R5 — vga.drv. Addresses: `{"offset": "0x45e", "file_offset": 40222}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 61]`.

instruction: `shl cx, 1`
bytes: `d1e1`
replacement: `01c9`
replacement_instruction: `add cx, cx`

## Record 4273

R5 — vga.drv. Addresses: `{"offset": "0x466"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 61, "AF_proof", "kills", 0]`.

instruction: `sub cx, di`

## Record 4274

R5 — vga.drv. Addresses: `{"offset": "0x476"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 61, "AF_proof", "kills", 1]`.

instruction: `dec cx`

## Record 4275

R5 — vga.drv. Addresses: `{"offset": "0x46b", "file_offset": 40235}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 62]`.

instruction: `shl al, 1`
bytes: `d0e0`
replacement: `00c0`
replacement_instruction: `add al, al`

## Record 4276

R5 — vga.drv. Addresses: `{"offset": "0x46f"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 62, "AF_proof", "kills", 0]`.

instruction: `cmp cx, word ptr [bp - 4]`

## Record 4277

R5 — vga.drv. Addresses: `{"offset": "0x46a"}`. Segment: 8; object: None.
Evidence: `history/386-direct-kernel-lab/r5/vga-review/build.json`; JSON path `[2, "sites", 62, "AF_proof", "kills", 1]`.

instruction: `inc cx`

## Record 5461

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 24372, "old_guard_rva": 733184, "old_fallback_rva": 704592, "resume_rva": 24378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports/XADD/build.json`; JSON path `[2, "sites", 0]`.

bytes: `e9c7d00a0090`
replacement: `f001410033c0`

## Record 5468

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[2, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5469

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[2, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5470

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/compact-imports-strict/GLU/build.json`; JSON path `[2, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5481

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79430, "file_offset": 79430}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[2, "sites", 0]`.

instruction: `imul ecx, ecx, 5`
bytes: `6bc905`
replacement: `8d0c89`
replacement_instruction: `lea ecx, [ecx + ecx*4]`

## Record 5482

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 79436, "file_offset": 79436}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[2, "sites", 1]`.

instruction: `imul edi, edi, 5`
bytes: `6bff05`
replacement: `8d3cbf`
replacement_instruction: `lea edi, [edi + edi*4]`

## Record 5483

R6 through R6e; exact final scope is identified in source — GLU32.DLL. Addresses: `{"rva": 62701, "file_offset": 62701}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[2, "sites", 2]`.

instruction: `imul eax, eax, 5`
bytes: `6bc005`
replacement: `8d0480`
replacement_instruction: `lea eax, [eax + eax*4]`

## Record 5486

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1514, "entry_rva": 1514, "guard_rva": 95936, "native_rva": 96064, "fallback_rva": 96074, "native_resume_rva": 1519, "resume_rva": 1538}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[5, "sites", 0]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9586601008945fcff15885e01003945fc75e8`
fallback_hex: `9cfab9586601008b0189c209daf009198945fc9d3945fce99c8efeff`
body: `pushfd;cli;mov ecx,91736;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9a58efeff`

## Record 5489

R6 through R6e; exact final scope is identified in source — WBEMCOMN.DLL. Addresses: `{"rva": 24372, "old_guard_rva": 733184, "old_fallback_rva": 704592, "resume_rva": 24378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[8, "sites", 0]`.

bytes: `e9c7d00a0090`
replacement: `f001410033c0`

## Record 5526

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7231, "guard_rva": 65664, "native_rva": 65792, "fallback_rva": 65802, "resume_rva": 7236}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 0]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e93a1bffff`

## Record 5527

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8782, "guard_rva": 66000, "native_rva": 66128, "fallback_rva": 66138, "resume_rva": 8787}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 1]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9f91fffff`

## Record 5528

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8809, "guard_rva": 66160, "native_rva": 66288, "fallback_rva": 66298, "resume_rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 2]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9741fffff`

## Record 5529

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8935, "guard_rva": 66496, "native_rva": 66624, "fallback_rva": 66634, "resume_rva": 8940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 3]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9a21effff`

## Record 5530

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 9025, "guard_rva": 66832, "native_rva": 66960, "fallback_rva": 66970, "resume_rva": 9030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 4]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ac1dffff`

## Record 5531

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 9093, "guard_rva": 67184, "native_rva": 67312, "fallback_rva": 67322, "resume_rva": 9098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 5]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9901cffff`

## Record 5532

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 13469, "guard_rva": 67344, "native_rva": 67472, "fallback_rva": 67482, "resume_rva": 13474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 6]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9082dffff`

## Record 5533

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 13551, "guard_rva": 67504, "native_rva": 67632, "fallback_rva": 67642, "resume_rva": 13556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 7]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9ba2cffff`

## Record 5534

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 22746, "guard_rva": 67664, "native_rva": 67792, "fallback_rva": 67802, "resume_rva": 22751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 8]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e90550ffff`

## Record 5535

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 22824, "guard_rva": 67824, "native_rva": 67952, "fallback_rva": 67962, "resume_rva": 22829}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 9]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9b34fffff`

## Record 5536

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 30436, "guard_rva": 67984, "native_rva": 68112, "fallback_rva": 68122, "resume_rva": 30441}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 10]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9cf6cffff`

## Record 5537

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 30945, "guard_rva": 68144, "native_rva": 68272, "fallback_rva": 68282, "resume_rva": 30950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 11]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92c6effff`

## Record 5538

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 35972, "guard_rva": 68304, "native_rva": 68432, "fallback_rva": 68442, "resume_rva": 35977}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92f81ffff`

## Record 5539

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 36417, "guard_rva": 68464, "native_rva": 68592, "fallback_rva": 68602, "resume_rva": 36422}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 13]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e94c82ffff`

## Record 5540

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37890, "guard_rva": 68624, "native_rva": 68752, "fallback_rva": 68762, "resume_rva": 37895}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96d87ffff`

## Record 5541

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37906, "guard_rva": 68784, "native_rva": 68912, "fallback_rva": 68922, "resume_rva": 37911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9dd86ffff`

## Record 5542

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37988, "guard_rva": 68944, "native_rva": 69072, "fallback_rva": 69082, "resume_rva": 37993}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f86ffff`

## Record 5543

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 38012, "guard_rva": 69104, "native_rva": 69232, "fallback_rva": 69242, "resume_rva": 38017}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/replacement-ledger.json`; JSON path `[11, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90786ffff`

## Record 5548

R6 through R6e; exact final scope is identified in source — ACPI.SYS. Addresses: `{"source_block_rva": 1514, "resume_rva": 1538, "init_rva": 88577, "original_init_rva": 78848}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[2]`.


## Record 5549

R6 through R6e; exact final scope is identified in source — acpi.sys. Addresses: `{"head": 1514, "entry_rva": 1514, "guard_rva": 95936, "native_rva": 96064, "fallback_rva": 96074, "native_resume_rva": 1519, "resume_rva": 1538}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json`; JSON path `[2, "site"]`.

operation: `LOCK OR`
original_span: `8bd0500bd3`
original_loop: `8bd0500bd3b9586601008945fcff15885e01003945fc75e8`
fallback_hex: `9cfab9586601008b0189c209daf009198945fc9d3945fce99c8efeff`
body: `pushfd;cli;mov ecx,91736;mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8bd0500bd3e9a58efeff`

## Record 5586

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 7231, "guard_rva": 65664, "native_rva": 65792, "fallback_rva": 65802, "resume_rva": 7236}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 0]`.

original_span: `8b45ec0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45ec0fc8e93a1bffff`

## Record 5587

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8782, "guard_rva": 66000, "native_rva": 66128, "fallback_rva": 66138, "resume_rva": 8787}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 1]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9f91fffff`

## Record 5588

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8809, "guard_rva": 66160, "native_rva": 66288, "fallback_rva": 66298, "resume_rva": 8814}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 2]`.

original_span: `8b45a00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45a00fc8e9741fffff`

## Record 5589

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 8935, "guard_rva": 66496, "native_rva": 66624, "fallback_rva": 66634, "resume_rva": 8940}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 3]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9a21effff`

## Record 5590

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 9025, "guard_rva": 66832, "native_rva": 66960, "fallback_rva": 66970, "resume_rva": 9030}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 4]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9ac1dffff`

## Record 5591

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 9093, "guard_rva": 67184, "native_rva": 67312, "fallback_rva": 67322, "resume_rva": 9098}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 5]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e9901cffff`

## Record 5592

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 13469, "guard_rva": 67344, "native_rva": 67472, "fallback_rva": 67482, "resume_rva": 13474}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 6]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9082dffff`

## Record 5593

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 13551, "guard_rva": 67504, "native_rva": 67632, "fallback_rva": 67642, "resume_rva": 13556}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 7]`.

original_span: `8b45f00fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f00fc8e9ba2cffff`

## Record 5594

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 22746, "guard_rva": 67664, "native_rva": 67792, "fallback_rva": 67802, "resume_rva": 22751}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 8]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e90550ffff`

## Record 5595

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 22824, "guard_rva": 67824, "native_rva": 67952, "fallback_rva": 67962, "resume_rva": 22829}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 9]`.

original_span: `8b45100fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45100fc8e9b34fffff`

## Record 5596

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 30436, "guard_rva": 67984, "native_rva": 68112, "fallback_rva": 68122, "resume_rva": 30441}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 10]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9cf6cffff`

## Record 5597

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 30945, "guard_rva": 68144, "native_rva": 68272, "fallback_rva": 68282, "resume_rva": 30950}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 11]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e92c6effff`

## Record 5598

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 35972, "guard_rva": 68304, "native_rva": 68432, "fallback_rva": 68442, "resume_rva": 35977}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 12]`.

original_span: `8b450c0fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b450c0fc8e92f81ffff`

## Record 5599

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 36417, "guard_rva": 68464, "native_rva": 68592, "fallback_rva": 68602, "resume_rva": 36422}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 13]`.

original_span: `8b45f40fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45f40fc8e94c82ffff`

## Record 5600

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37890, "guard_rva": 68624, "native_rva": 68752, "fallback_rva": 68762, "resume_rva": 37895}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 14]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e96d87ffff`

## Record 5601

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37906, "guard_rva": 68784, "native_rva": 68912, "fallback_rva": 68922, "resume_rva": 37911}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 15]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e9dd86ffff`

## Record 5602

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 37988, "guard_rva": 68944, "native_rva": 69072, "fallback_rva": 69082, "resume_rva": 37993}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 16]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e98f86ffff`

## Record 5603

R6 through R6e; exact final scope is identified in source — 1394BUS.SYS. Addresses: `{"entry_rva": 38012, "guard_rva": 69104, "native_rva": 69232, "fallback_rva": 69242, "resume_rva": 38017}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/bswap-caves/build.json`; JSON path `[2, "sites", 17]`.

original_span: `8b45080fc8`
guard_hex: `9c609c5889c13500002000509d9c58519d31c8a900002000741d31c00fa285c07415b8010000000fa225000f00003d000400007225eb1f89e283e4fc9c5889c13500000400509d9c58519d89d431c8a9000004007404619deb26619deb2c`
native_hex: `8b45080fc8e90786ffff`

## Record 5606

R6 through R6e; exact final scope is identified in source — not identified in this record. Addresses: `{"rva": 24372, "old_guard_rva": 733184, "old_fallback_rva": 704592, "resume_rva": 24378}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r6/second-pass/xadd/build.json`; JSON path `[2, "sites", 0]`.

bytes: `e9c7d00a0090`
replacement: `f001410033c0`

## Record 5814

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"original_entry_rva": 2629, "initializer_rva": 21504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[2]`.

bytes: `31744`

## Record 5815

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 8950, "instruction_rva": 8952}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[2, "sites", 0]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5816

R8 research only; not in active ISO — smc8020m.sys. Addresses: `{"prefix_rva": 9299, "instruction_rva": 9301}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r8-prefix-movzx/build.json`; JSON path `[2, "sites", 1]`.

original_instruction: `668bc8`
replacement_instruction: `0fb7c8`

## Record 5956

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 35, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5957

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 35, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5958

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 35, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5959

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 35, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5960

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 36, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5961

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 36, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5962

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 36, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5963

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 36, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5964

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 37, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5965

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 37, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5966

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 37, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5967

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 37, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5968

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 38, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5969

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 38, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5970

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 38, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5971

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 38, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5972

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 39, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5973

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 39, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5974

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 39, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5975

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 39, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5976

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111327}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 40, "site", "parts", 0]`.

instruction: `mov eax, ebx`
bytes: `8bc3`

## Record 5977

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111329}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 40, "site", "parts", 1]`.

instruction: `imul eax, eax, 0x7fffffff`
bytes: `69c0ffffff7f`

## Record 5978

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111335}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 40, "site", "parts", 2]`.

instruction: `add eax, edi`
bytes: `03c7`

## Record 5979

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 111337}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 40, "site", "parts", 3]`.

instruction: `shl eax, 1`
bytes: `d1e0`

## Record 5980

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 41, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5981

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 41, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5982

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 41, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5983

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 42, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5984

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 42, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5985

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 42, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5986

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 43, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5987

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 43, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5988

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 43, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5989

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 44, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5990

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 44, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5991

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 44, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5992

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 45, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5993

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 45, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5994

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 45, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5995

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55813}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 46, "site", "parts", 0]`.

instruction: `mov ecx, edx`
bytes: `8bca`

## Record 5996

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55815}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 46, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 5997

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 55821}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 46, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 5998

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 47, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 5999

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 47, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6000

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 47, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6001

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 48, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 6002

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 48, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6003

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 48, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6004

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 49, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 6005

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 49, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6006

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 49, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6007

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 50, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 6008

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 50, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6009

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 50, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6010

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 51, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 6011

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 51, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6012

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 51, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6013

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53730}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 52, "site", "parts", 0]`.

instruction: `mov ecx, edi`
bytes: `8bcf`

## Record 6014

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53732}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 52, "site", "parts", 1]`.

instruction: `imul ecx, ecx, 0x204`
bytes: `69c904020000`

## Record 6015

R9 research only; not in active ISO — msvcrt.dll. Addresses: `{"address": 53738}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 52, "site", "parts", 2]`.

instruction: `lea ecx, [ecx + eax + 0x144]`
bytes: `8d8c0144010000`

## Record 6016

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 53, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6017

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 53, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6018

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 53, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6019

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 53, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6020

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 54, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6021

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 54, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6022

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 54, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6023

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 54, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6024

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 55, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6025

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 55, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6026

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 55, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6027

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 55, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6028

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6985}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 56, "site", "parts", 0]`.

instruction: `sub cx, 0x20`
bytes: `83e920`

## Record 6029

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 56, "site", "parts", 1]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6030

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 56, "site", "parts", 2]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6031

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 56, "site", "parts", 3]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6032

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 57, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6033

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 57, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6034

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 57, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6035

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 58, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6036

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 58, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6037

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 58, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6038

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 59, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6039

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 59, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6040

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 59, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6041

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 60, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6042

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 60, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6043

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 60, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6044

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 61, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6045

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 61, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6046

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 61, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6047

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 62, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6048

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 62, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6049

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 62, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6050

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 63, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6051

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 63, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6052

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 63, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6053

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6988}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 64, "site", "parts", 0]`.

instruction: `sub ax, cx`
bytes: `2bc1`

## Record 6054

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6990}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 64, "site", "parts", 1]`.

instruction: `mov dl, al`
bytes: `8ad0`

## Record 6055

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 6992}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 64, "site", "parts", 2]`.

instruction: `imul ax, ax, 5`
bytes: `6bc005`

## Record 6056

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 65, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6057

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 65, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6058

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 65, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6059

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 65, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6060

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 65, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6061

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 66, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6062

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 66, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6063

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 66, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6064

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 66, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6065

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 66, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6066

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 67, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6067

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 67, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6068

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 67, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6069

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 67, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6070

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 67, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6071

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 68, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6072

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 68, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6073

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 68, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6074

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 68, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6075

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 68, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6076

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 69, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6077

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 69, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6078

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 69, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6079

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 69, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6080

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 69, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6081

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 70, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6082

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 70, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6083

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 70, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6084

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 70, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6085

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 70, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6086

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 305}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 71, "site", "parts", 0]`.

instruction: `xor ax, dx`
bytes: `33c2`

## Record 6087

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 307}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 71, "site", "parts", 1]`.

instruction: `sub ax, dx`
bytes: `2bc2`

## Record 6088

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 309}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 71, "site", "parts", 2]`.

instruction: `add ax, 0x30`
bytes: `83c030`

## Record 6089

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 312}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 71, "site", "parts", 3]`.

instruction: `shl ax, 8`
bytes: `c1e008`

## Record 6090

R9 research only; not in active ISO — vga.drv. Addresses: `{"address": 315}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 71, "site", "parts", 4]`.

instruction: `mov al, 0x20`
bytes: `b020`

## Record 6170

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 89, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6171

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 89, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6172

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 89, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6173

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 89, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6174

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 89, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6175

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 90, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6176

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 90, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6177

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 90, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6178

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 90, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6179

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 90, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6180

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 91, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6181

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 91, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6182

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 91, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6183

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 91, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6184

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 91, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6185

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 92, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6186

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 92, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6187

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 92, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6188

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 92, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6189

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 92, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6190

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 93, "site", "parts", 0]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6191

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 93, "site", "parts", 1]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6192

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 93, "site", "parts", 2]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6193

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 93, "site", "parts", 3]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6194

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13392}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 93, "site", "parts", 4]`.

instruction: `imul ecx, ebx`
bytes: `0fafcb`

## Record 6195

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 94, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6196

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 94, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6197

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 94, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6198

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 94, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6199

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 94, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6200

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 95, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6201

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 95, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6202

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 95, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6203

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 95, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6204

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 95, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6205

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 96, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6206

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 96, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6207

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 96, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6208

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 96, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6209

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 96, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6210

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 97, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6211

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 97, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6212

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 97, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6213

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 97, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6214

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 97, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6215

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 98, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6216

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 98, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6217

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 98, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6218

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 98, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6219

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 98, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6220

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 99, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6221

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 99, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6222

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 99, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6223

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 99, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6224

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13389}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 99, "site", "parts", 4]`.

instruction: `and cl, 0xfc`
bytes: `80e1fc`

## Record 6225

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 100, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6226

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 100, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6227

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 100, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6228

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 100, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6229

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 101, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6230

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 101, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6231

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 101, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6232

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 101, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6233

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 102, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6234

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 102, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6235

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 102, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6236

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 102, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6237

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 103, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6238

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 103, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6239

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 103, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6240

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 103, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6241

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 104, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6242

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 104, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6243

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 104, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6244

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 104, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6245

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 105, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6246

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 105, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6247

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 105, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6248

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 105, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6249

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 106, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6250

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 106, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6251

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 106, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6252

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 106, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6253

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13377}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 107, "site", "parts", 0]`.

instruction: `movzx ecx, cx`
bytes: `0fb7c9`

## Record 6254

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13380}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 107, "site", "parts", 1]`.

instruction: `imul ecx, ebp`
bytes: `0fafcd`

## Record 6255

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13383}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 107, "site", "parts", 2]`.

instruction: `add ecx, 0x1f`
bytes: `83c11f`

## Record 6256

R9 research only; not in active ISO — gdi32.dll. Addresses: `{"address": 13386}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 107, "site", "parts", 3]`.

instruction: `sar ecx, 3`
bytes: `c1f903`

## Record 6257

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 108, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6258

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 108, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6259

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 108, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6260

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 109, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6261

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 109, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6262

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 109, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6263

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 110, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6264

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 110, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6265

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 110, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6266

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 111, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6267

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 111, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6268

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 111, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6269

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 112, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6270

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 112, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6271

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 112, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6272

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 113, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6273

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 113, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6274

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 113, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6275

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 114, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6276

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 114, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6277

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 114, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6278

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 115, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6279

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 115, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6280

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 115, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6281

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 116, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6282

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 116, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6283

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 116, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6284

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2499}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 117, "site", "parts", 0]`.

instruction: `neg ax`
bytes: `f7d8`

## Record 6285

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2501}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 117, "site", "parts", 1]`.

instruction: `imul ax, ax, 6`
bytes: `6bc006`

## Record 6286

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 2504}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 117, "site", "parts", 2]`.

instruction: `add si, ax`
bytes: `03f0`

## Record 6287

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 118, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6288

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 118, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6289

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 118, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6290

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 119, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6291

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 119, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6292

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 119, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6293

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 120, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6294

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 120, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6295

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 120, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6296

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 121, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6297

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 121, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6298

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 121, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6299

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 122, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6300

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 122, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6301

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 122, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6302

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 123, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6303

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 123, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6304

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 123, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6305

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 124, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6306

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 124, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6307

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 124, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6308

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 125, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6309

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 125, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6310

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 125, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6311

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8596}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 126, "site", "parts", 0]`.

instruction: `mov esi, eax`
bytes: `668bf0`

## Record 6312

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8599}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 126, "site", "parts", 1]`.

instruction: `and esi, 0xe0000000`
bytes: `6681e6000000e0`

## Record 6313

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 8606}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 126, "site", "parts", 2]`.

instruction: `cmp esi, 0xc0000000`
bytes: `6681fe000000c0`

## Record 6314

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 127, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6315

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 127, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6316

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 127, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6317

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 128, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6318

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 128, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6319

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 128, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6320

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 129, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6321

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 129, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6322

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 129, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6323

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 130, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6324

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 130, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6325

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 130, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6326

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 131, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6327

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 131, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6328

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 131, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6329

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 132, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6330

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 132, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6331

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 132, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6332

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 133, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6333

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 133, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6334

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 133, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6335

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1791}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 134, "site", "parts", 0]`.

instruction: `add eax, 0xf`
bytes: `6683c00f`

## Record 6336

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1795}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 134, "site", "parts", 1]`.

instruction: `and eax, 0xfffffff0`
bytes: `6683e0f0`

## Record 6337

R9 research only; not in active ISO — dibeng.dll. Addresses: `{"address": 1799}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 134, "site", "parts", 2]`.

instruction: `shr eax, 3`
bytes: `66c1e803`

## Record 6338

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 135, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6339

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 135, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6340

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 135, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6341

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 135, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6342

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 135, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6343

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 136, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6344

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 136, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6345

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 136, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6346

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 136, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6347

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 136, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6348

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 137, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6349

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 137, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6350

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 137, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6351

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 137, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6352

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 137, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6353

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 138, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6354

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 138, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6355

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 138, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6356

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 138, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6357

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 138, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6358

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 139, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6359

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 139, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6360

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 139, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6361

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 139, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6362

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 139, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6363

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 140, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6364

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 140, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6365

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 140, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6366

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 140, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6367

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9142}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 140, "site", "parts", 4]`.

instruction: `inc si`
bytes: `46`

## Record 6368

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 141, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6369

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 141, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6370

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 141, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6371

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 141, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6372

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 142, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6373

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 142, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6374

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 142, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6375

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 142, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6376

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 143, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6377

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 143, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6378

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 143, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6379

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 143, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6380

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 144, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6381

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 144, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6382

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 144, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6383

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 144, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6384

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 145, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6385

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 145, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6386

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 145, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6387

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 145, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6388

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 146, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6389

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 146, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6390

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 146, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6391

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 146, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6392

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 147, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6393

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 147, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6394

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 147, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6395

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9140}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 147, "site", "parts", 3]`.

instruction: `mov di, ax`
bytes: `8bf8`

## Record 6396

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 148, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6397

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 148, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6398

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 148, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6399

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 149, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6400

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 149, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6401

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 149, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6402

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 150, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6403

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 150, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6404

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 150, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6405

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 151, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6406

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 151, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6407

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 151, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6408

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 152, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6409

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 152, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6410

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 152, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6411

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 153, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6412

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 153, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6413

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 153, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6414

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 154, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6415

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 154, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6416

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 154, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6417

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 155, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6418

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 155, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6419

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 155, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6420

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 156, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6421

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 156, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6422

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 156, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6423

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 157, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6424

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 157, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6425

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 157, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6426

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9132}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 158, "site", "parts", 0]`.

instruction: `imul cx, di, 0xa`
bytes: `6bcf0a`

## Record 6427

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9135}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 158, "site", "parts", 1]`.

instruction: `add ax, cx`
bytes: `03c1`

## Record 6428

R9 research only; not in active ISO — gdi.exe. Addresses: `{"address": 9137}`. Segment: None; object: None.
Evidence: `history/386-direct-kernel-lab/r9-maximum-performance/catalog/candidates.json`; JSON path `["candidates", 158, "site", "parts", 2]`.

instruction: `sub ax, 0x30`
bytes: `2d3000`

## Record 6818

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0x1d70"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 0, "instructions", 0]`.

bytes: `8b4c2404`

## Record 6819

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0x1d74"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 0, "instructions", 1]`.

bytes: `8b542408`

## Record 6820

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee1c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 1, "instructions", 0]`.

bytes: `8b01`

## Record 6821

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee1e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 1, "instructions", 1]`.

bytes: `f00fb111`

## Record 6822

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee25"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 2, "instructions", 0]`.

bytes: `b8ffffffff`

## Record 6823

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee30"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 3, "instructions", 0]`.

bytes: `b801000000`

## Record 6824

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee40"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 4, "instructions", 0]`.

bytes: `8b442404`

## Record 6825

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee44"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 4, "instructions", 1]`.

bytes: `0fb111`

## Record 6826

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee81"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 5, "instructions", 0]`.

bytes: `8bc2`

## Record 6827

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xee83"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 5, "instructions", 1]`.

bytes: `f00fc101`

## Record 6828

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbb87"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 6, "instructions", 0]`.

bytes: `f00fb10a`

## Record 6829

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbb8b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 6, "instructions", 1]`.

bytes: `b800000000`

## Record 6830

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbbb8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 7, "instructions", 0]`.

bytes: `f00fb10a`

## Record 6831

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbbbc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 7, "instructions", 1]`.

bytes: `b800000000`

## Record 6832

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbbfe"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 8, "instructions", 0]`.

bytes: `f00fb10a`

## Record 6833

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbc02"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 8, "instructions", 1]`.

bytes: `b800000000`

## Record 6834

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbc2e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 9, "instructions", 0]`.

bytes: `f00fb10a`

## Record 6835

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbc32"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 9, "instructions", 1]`.

bytes: `b800000000`

## Record 6836

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbd7b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 10, "instructions", 0]`.

bytes: `f00fb10a`

## Record 6837

Historical installation and compatibility — not identified in this record. Addresses: `{"address": "0xbd7f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 10, "instructions", 1]`.

bytes: `b800000000`

## Record 6838

Historical installation and compatibility — KERNEL32.DLL. Addresses: `{"address": "0x431f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 11, "instructions", 0]`.

bytes: `0fc101`

## Record 6839

Historical installation and compatibility — KERNEL32.DLL. Addresses: `{"address": "0x4346"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 12, "instructions", 0]`.

bytes: `0fc101`

## Record 6840

Historical installation and compatibility — KERNEL32.DLL. Addresses: `{"address": "0x4383"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 13, "instructions", 0]`.

bytes: `0fb111`

## Record 6841

Historical installation and compatibility — KERNEL32.DLL. Addresses: `{"address": "0x43b0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 14, "instructions", 0]`.

bytes: `0fc101`

## Record 6842

Historical installation and compatibility — SHLWAPI.DLL. Addresses: `{"address": "0x172a5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 15, "instructions", 0]`.

bytes: `55`

## Record 6843

Historical installation and compatibility — SHLWAPI.DLL. Addresses: `{"address": "0x172a6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 15, "instructions", 1]`.

bytes: `8bec`

## Record 6844

Historical installation and compatibility — SHLWAPI.DLL. Addresses: `{"address": "0x172a8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 15, "instructions", 2]`.

bytes: `8b4d08`

## Record 6845

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13023"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 16, "instructions", 0]`.

bytes: `0fc8`

## Record 6846

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13025"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 16, "instructions", 1]`.

bytes: `8b5210`

## Record 6847

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13755"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 17, "instructions", 0]`.

bytes: `0fc8`

## Record 6848

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13757"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 17, "instructions", 1]`.

bytes: `8b5210`

## Record 6849

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139ec"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 18, "instructions", 0]`.

bytes: `0fc8`

## Record 6850

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139ee"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 18, "instructions", 1]`.

bytes: `8bd8`

## Record 6851

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139f0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 18, "instructions", 2]`.

bytes: `8b4508`

## Record 6852

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139f3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 19, "instructions", 0]`.

bytes: `0fc8`

## Record 6853

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139f5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 19, "instructions", 1]`.

bytes: `3bc7`

## Record 6854

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x139f7"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 19, "instructions", 2]`.

bytes: `897d08`

## Record 6855

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13b36"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 20, "instructions", 0]`.

bytes: `0fc8`

## Record 6856

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13b38"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 20, "instructions", 1]`.

bytes: `8b11`

## Record 6857

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13b3a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 20, "instructions", 2]`.

bytes: `33ff`

## Record 6858

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13bc0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 21, "instructions", 0]`.

bytes: `0fc8`

## Record 6859

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13bc2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 21, "instructions", 1]`.

bytes: `8945ec`

## Record 6860

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13d45"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 22, "instructions", 0]`.

bytes: `0fc8`

## Record 6861

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13d47"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 22, "instructions", 1]`.

bytes: `8d55fc`

## Record 6862

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13daf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 23, "instructions", 0]`.

bytes: `0fc8`

## Record 6863

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13db1"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 23, "instructions", 1]`.

bytes: `8365b400`

## Record 6864

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13e31"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 24, "instructions", 0]`.

bytes: `0fc8`

## Record 6865

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13e33"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 24, "instructions", 1]`.

bytes: `8365b400`

## Record 6866

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ea9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 25, "instructions", 0]`.

bytes: `0fc8`

## Record 6867

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13eab"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 25, "instructions", 1]`.

bytes: `6a20`

## Record 6868

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ead"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 25, "instructions", 2]`.

bytes: `59`

## Record 6869

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ecb"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 26, "instructions", 0]`.

bytes: `0fc8`

## Record 6870

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ecd"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 26, "instructions", 1]`.

bytes: `8bd0`

## Record 6871

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ecf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 26, "instructions", 2]`.

bytes: `8975fc`

## Record 6872

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13ed8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 27, "instructions", 0]`.

bytes: `0fc8`

## Record 6873

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x13eda"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 27, "instructions", 1]`.

bytes: `8d4d14`

## Record 6874

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b3c1"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 28, "instructions", 0]`.

bytes: `0fc8`

## Record 6875

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b3c3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 28, "instructions", 1]`.

bytes: `8b5210`

## Record 6876

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b57d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 29, "instructions", 0]`.

bytes: `0fc8`

## Record 6877

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b57f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 29, "instructions", 1]`.

bytes: `8b5210`

## Record 6878

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b70d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 30, "instructions", 0]`.

bytes: `0fc8`

## Record 6879

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b70f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 30, "instructions", 1]`.

bytes: `8b11`

## Record 6880

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1b711"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 30, "instructions", 2]`.

bytes: `33ff`

## Record 6881

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x2999"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 31, "instructions", 0]`.

bytes: `f00fc101`

## Record 6882

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x299d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 31, "instructions", 1]`.

bytes: `83f801`

## Record 6883

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xf700"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 32, "instructions", 0]`.

bytes: `f00fc101`

## Record 6884

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xf704"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 32, "instructions", 1]`.

bytes: `33c9`

## Record 6885

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xf787"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 33, "instructions", 0]`.

bytes: `f00fc101`

## Record 6886

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xf78b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 33, "instructions", 1]`.

bytes: `b8f72b0000`

## Record 6887

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xfb2c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 34, "instructions", 0]`.

bytes: `f00fc101`

## Record 6888

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xfb30"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 34, "instructions", 1]`.

bytes: `8b4df4`

## Record 6889

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xfc71"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 35, "instructions", 0]`.

bytes: `f00fc101`

## Record 6890

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0xfc75"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 35, "instructions", 1]`.

bytes: `8b4df4`

## Record 6891

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x100c0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 36, "instructions", 0]`.

bytes: `f00fc101`

## Record 6892

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x100c4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 36, "instructions", 1]`.

bytes: `8b4df4`

## Record 6893

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x104e3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 37, "instructions", 0]`.

bytes: `f00fc101`

## Record 6894

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x104e7"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 37, "instructions", 1]`.

bytes: `8b4df4`

## Record 6895

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1c047"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 38, "instructions", 0]`.

bytes: `f00fc101`

## Record 6896

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x1c04b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 38, "instructions", 1]`.

bytes: `894728`

## Record 6897

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x2a660"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 39, "instructions", 0]`.

bytes: `f00fc101`

## Record 6898

Historical installation and compatibility — TCPIP.SYS. Addresses: `{"address": "0x2a664"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 39, "instructions", 1]`.

bytes: `681cf30300`

## Record 6899

Historical installation and compatibility — MSXML.DLL. Addresses: `{"address": "0xd5f6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 40, "instructions", 0]`.

bytes: `8b4c2404`

## Record 6900

Historical installation and compatibility — MSXML.DLL. Addresses: `{"address": "0xd5fa"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 40, "instructions", 1]`.

bytes: `8b542408`

## Record 6901

Historical installation and compatibility — MSXML.DLL. Addresses: `{"address": "0xd608"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 41, "instructions", 0]`.

bytes: `8b4c2404`

## Record 6902

Historical installation and compatibility — MSXML.DLL. Addresses: `{"address": "0xd60c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 41, "instructions", 1]`.

bytes: `8b442408`

## Record 6903

Historical installation and compatibility — MSDART32.DLL. Addresses: `{"address": "0x18a3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 42, "instructions", 0]`.

bytes: `f00fb10e`

## Record 6904

Historical installation and compatibility — MSDART32.DLL. Addresses: `{"address": "0x18a7"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 42, "instructions", 1]`.

bytes: `85c0`

## Record 6905

Historical installation and compatibility — MSDART32.DLL. Addresses: `{"address": "0x1ef2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 43, "instructions", 0]`.

bytes: `f00fb10e`

## Record 6906

Historical installation and compatibility — MSDART32.DLL. Addresses: `{"address": "0x1ef6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 43, "instructions", 1]`.

bytes: `3bc2`

## Record 6907

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x222e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 44, "instructions", 0]`.

bytes: `f00fb111`

## Record 6908

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2232"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 44, "instructions", 1]`.

bytes: `3bf0`

## Record 6909

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2296"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 45, "instructions", 0]`.

bytes: `f00fb111`

## Record 6910

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x229a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 45, "instructions", 1]`.

bytes: `3bc7`

## Record 6911

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x385d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 46, "instructions", 0]`.

bytes: `f00fb10e`

## Record 6912

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x3861"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 46, "instructions", 1]`.

bytes: `5e`

## Record 6913

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x1ae26"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 47, "instructions", 0]`.

bytes: `f00fb111`

## Record 6914

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x1ae2a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 47, "instructions", 1]`.

bytes: `3bc3`

## Record 6915

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d0b6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 48, "instructions", 0]`.

bytes: `f00fb111`

## Record 6916

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d0ba"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 48, "instructions", 1]`.

bytes: `85c0`

## Record 6917

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d322"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 49, "instructions", 0]`.

bytes: `8b55f8`

## Record 6918

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d325"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 49, "instructions", 1]`.

bytes: `f00fb111`

## Record 6919

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d3ce"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 50, "instructions", 0]`.

bytes: `f00fb111`

## Record 6920

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d3d2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 50, "instructions", 1]`.

bytes: `3bf0`

## Record 6921

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d498"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 51, "instructions", 0]`.

bytes: `f00fb111`

## Record 6922

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d49c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 51, "instructions", 1]`.

bytes: `3bf8`

## Record 6923

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d53c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 52, "instructions", 0]`.

bytes: `f00fb111`

## Record 6924

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d540"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 52, "instructions", 1]`.

bytes: `3bf8`

## Record 6925

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d598"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 53, "instructions", 0]`.

bytes: `f00fb111`

## Record 6926

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d59c"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 53, "instructions", 1]`.

bytes: `3bf8`

## Record 6927

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d61b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 54, "instructions", 0]`.

bytes: `f00fb111`

## Record 6928

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d61f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 54, "instructions", 1]`.

bytes: `3945fc`

## Record 6929

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d661"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 55, "instructions", 0]`.

bytes: `f00fb111`

## Record 6930

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d665"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 55, "instructions", 1]`.

bytes: `3945fc`

## Record 6931

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d735"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 56, "instructions", 0]`.

bytes: `f00fb111`

## Record 6932

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d739"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 56, "instructions", 1]`.

bytes: `85c0`

## Record 6933

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d79a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 57, "instructions", 0]`.

bytes: `f00fb111`

## Record 6934

Historical installation and compatibility — ODBC32.DLL. Addresses: `{"address": "0x2d79e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 57, "instructions", 1]`.

bytes: `3bc7`

## Record 6935

Historical installation and compatibility — SQLOLEDB.DLL. Addresses: `{"address": "0x1d1e"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 58, "instructions", 0]`.

bytes: `55`

## Record 6936

Historical installation and compatibility — SQLOLEDB.DLL. Addresses: `{"address": "0x1d1f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 58, "instructions", 1]`.

bytes: `8bec`

## Record 6937

Historical installation and compatibility — SQLOLEDB.DLL. Addresses: `{"address": "0x1d21"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 58, "instructions", 2]`.

bytes: `56`

## Record 6938

Historical installation and compatibility — SQLOLEDB.DLL. Addresses: `{"address": "0x1d22"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 58, "instructions", 3]`.

bytes: `8b7508`

## Record 6939

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5d5b"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 59, "instructions", 0]`.

bytes: `f00fb111`

## Record 6940

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5d5f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 59, "instructions", 1]`.

bytes: `3bf0`

## Record 6941

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5dbe"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 60, "instructions", 0]`.

bytes: `f00fb111`

## Record 6942

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5dc2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 60, "instructions", 1]`.

bytes: `3bf0`

## Record 6943

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5e1d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 61, "instructions", 0]`.

bytes: `f00fb111`

## Record 6944

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5e21"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 61, "instructions", 1]`.

bytes: `85c0`

## Record 6945

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5e61"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 62, "instructions", 0]`.

bytes: `f00fb111`

## Record 6946

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5e65"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 62, "instructions", 1]`.

bytes: `3bf0`

## Record 6947

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5eba"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 63, "instructions", 0]`.

bytes: `f00fb111`

## Record 6948

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5ebe"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 63, "instructions", 1]`.

bytes: `3bc6`

## Record 6949

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5ee2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 64, "instructions", 0]`.

bytes: `f00fb111`

## Record 6950

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5ee6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 64, "instructions", 1]`.

bytes: `3bf0`

## Record 6951

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f01"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 65, "instructions", 0]`.

bytes: `f00fb111`

## Record 6952

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f05"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 65, "instructions", 1]`.

bytes: `3bf0`

## Record 6953

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f4f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 66, "instructions", 0]`.

bytes: `f00fb111`

## Record 6954

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f53"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 66, "instructions", 1]`.

bytes: `3bc7`

## Record 6955

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f90"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 67, "instructions", 0]`.

bytes: `f00fb111`

## Record 6956

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5f94"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 67, "instructions", 1]`.

bytes: `3bf8`

## Record 6957

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5faf"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 68, "instructions", 0]`.

bytes: `f00fb111`

## Record 6958

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x5fb3"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 68, "instructions", 1]`.

bytes: `3bf8`

## Record 6959

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x6026"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 69, "instructions", 0]`.

bytes: `f00fb111`

## Record 6960

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x602a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 69, "instructions", 1]`.

bytes: `85c0`

## Record 6961

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x6073"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 70, "instructions", 0]`.

bytes: `f00fb111`

## Record 6962

Historical installation and compatibility — MTXDM.DLL. Addresses: `{"address": "0x6077"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 70, "instructions", 1]`.

bytes: `85c0`

## Record 6963

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x1860"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 0]`.

bytes: `8b4c2404`

## Record 6964

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x1864"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 1]`.

bytes: `8b542408`

## Record 6965

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x1868"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 2]`.

bytes: `8b01`

## Record 6966

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x186a"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 3]`.

bytes: `0fb111`

## Record 6967

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x186d"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 4]`.

bytes: `75fb`

## Record 6968

Historical installation and compatibility — MSJAVA.DLL. Addresses: `{"address": "0x186f"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 71, "instructions", 5]`.

bytes: `c20800`

## Record 6969

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x4fef"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 0]`.

bytes: `a180f4a278`

## Record 6970

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x4ff4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 1]`.

bytes: `3bc7`

## Record 6971

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x4ff6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 2]`.

bytes: `0f85ec640000`

## Record 6972

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x4ffc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 3]`.

bytes: `a184f4a278`

## Record 6973

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x5001"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 4]`.

bytes: `3bc7`

## Record 6974

Historical installation and compatibility — MSOERT2.DLL. Addresses: `{"address": "0x5003"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/instruction-inventory.json`; JSON path `["sites", 72, "instructions", 5]`.

bytes: `0f85ed640000`

## Record 6975

Historical installation and compatibility — not identified in this record. Addresses: `{"file_offset": "0x2019"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-CPU-name-tests.json`; JSON path `[]`.


## Record 6976

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfd0"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 0]`.

instruction: `pushfd `
bytes: `669c`

## Record 6977

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfd2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 1]`.

instruction: `push eax`
bytes: `6650`

## Record 6978

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfd4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 2]`.

instruction: `cli `
bytes: `fa`

## Record 6979

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfd5"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 3]`.

instruction: `and word ptr [0xf6], 0xfffe`
bytes: `8326f600fe`

## Record 6980

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfda"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 4]`.

instruction: `pushfd `
bytes: `669c`

## Record 6981

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfdc"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 5]`.

instruction: `pop eax`
bytes: `6658`

## Record 6982

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfde"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 6]`.

instruction: `or eax, 0x40000`
bytes: `660d00000400`

## Record 6983

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfe4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 7]`.

instruction: `push eax`
bytes: `6650`

## Record 6984

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfe6"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 8]`.

instruction: `popfd `
bytes: `669d`

## Record 6985

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfe8"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 9]`.

instruction: `pushfd `
bytes: `669c`

## Record 6986

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfea"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 10]`.

instruction: `pop eax`
bytes: `6658`

## Record 6987

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcfec"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 11]`.

instruction: `test eax, 0x40000`
bytes: `66a900000400`

## Record 6988

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcff2"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 12]`.

instruction: `je 0xcdf9`
bytes: `7405`

## Record 6989

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcff4"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 13]`.

instruction: `or word ptr [0xf6], 1`
bytes: `830ef60001`

## Record 6990

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcff9"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 14]`.

instruction: `pop eax`
bytes: `6658`

## Record 6991

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcffb"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 15]`.

instruction: `popfd `
bytes: `669d`

## Record 6992

Historical installation and compatibility — not identified in this record. Addresses: `{"offset": "0xcffd"}`. Segment: None; object: None.
Evidence: `history/386-windows-patch-documentation/Me-media-AC-tests.json`; JSON path `["stub_instructions", 16]`.

instruction: `ret `
bytes: `c3`
