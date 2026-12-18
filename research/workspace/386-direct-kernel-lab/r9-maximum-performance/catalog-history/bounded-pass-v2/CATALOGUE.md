# Windows 9x superoptimization candidate catalogue

Each entry is a research candidate, not an integration approval. Full SSA, counterexamples, exact locations, live masks and CPU estimates are in candidates.json. Same-size or shorter code is not automatically faster. No Windows byte range is freed by this catalogue.

## Candidate 1

ID: `46de2b32d939ad79cf72f08c0cb4a6329f7cb20808dbd3f09ac1a7f23416fb4c`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `b92ed40c4f680623717639c87c23a6c4de8be7755e2097c55af8fa4864db717e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 2

ID: `d590d5d105839e0a1db44900aecfbd1e6f1679a40c0d0b347e2c6ef429dbc765`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 21c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `62e31601f236a46e027bff0e44c027c846ff3b80c7383e31bd4552b48544d904`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 3

ID: `127f677c1bd1e2059266fe668e581d87001d75666a9ffbdd8b267ec711baf82b`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; add ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c100 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `c2f22411e1c8f340e6a4dabf85cc6aa53f5cef66263c9163f38a8b57b4805bda`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 4

ID: `a6b5099ae946c301a132564d0aeb0d4e215752eb1fe02906cedbc5b75b8e8c34`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c900 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `8a655ebb02b778d01a1b3afb2a65673b8f53ec574c032c7eb3ca8dd45b1c6ce7`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 5

ID: `4cea230fd5fb383f497553d5c11c959d72b7411021211d9b2339bf91005ffcc8`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 2 ; sar ecx, 1 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f902 d1f9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `c10775ef3600607c4031835be38fb7fcb13d11245693662b11ace34397f975c9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 50.000 | pending | no |
| dx2 | 45.000 | 48.000 | pending | no |
| dx4 | 45.000 | 48.000 | pending | no |
| am5x86 | 45.000 | 48.000 | pending | no |
| am5x86_160 | 45.000 | 48.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 6

ID: `6f6ad9252b29f1a3f166054fda487412a0cc289ed8cc58cc570105d15cd51b0d`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d491f c1f903 80e1fc` (15).

Z3: **unsat**. Query: `000b402836566ebdd6d2e32ad4a3566e5f0db547e95d118373553410fe32ae31`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 7

ID: `f80ce0539add3ae4684ec5fc48c4008873bc08420e7a1a545de41e462dd5c85f`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `30ca9dc11f8520c8878734d0fb7b08460924e29f4dd2c264960232a26dd41d1e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 8

ID: `5b454288efed2237ce563d9efac3ed0ef42911259007639aa103d5653f1ee5ad`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `2463938f2006c07ebeaa1d8be5bf6f3ea48c5d0f274685eff3e268837329f8d3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 9

ID: `59efe9556f88dcfab947c8ac1d96e765f16054afe16414011924131d39eed452`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `c0787fe5f2db6121570da4cc5c8e20f07f2060d89e51d2523f18770550c35163`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 10

ID: `19a794a330733efb25a4dd60e172d2d622b674457be6ce4cd7dad73ed5af369e`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `03fb9b4aeff953b745b3701f3ecbb870bbf902adc3ce26b555f4a1a526cc8d48`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 11

ID: `e428a2a7593879171e25150628a38efe9e84938ae5733e6ff98b19d79aa39014`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `265a588f95b803a57078eaac6077321bdf543f5b53323ab83804f4643310f07a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 12

ID: `e8f280d98ee6b95962f8fe58ebf22d6fdd24c463bb671893eb7301238ef5695b`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `4dbf756246b889a6b53896ffa4a68c5d6dacbc22ac30427c09579c484481ba54`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 13

ID: `29f1076bc601c191bb05f5031227bfc400da17dd46069700307af8089bd18afc`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `8fae4e90ad3f0149ace6b398afdf6b84aa729ed0fcf82bdc65d8fdc12da473ce`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 14

ID: `80612031f0c49591d704027dd4413ef2516bca14d975b1ba2192292e1f657341`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903` (15).

Z3: **unsat**. Query: `388819671a5d5edd58fc3b063e242fe86536e0385b315ff3786c2f740afdee35`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 15

ID: `f621ea6515d32299bd049776e9fb1fdc99d2ecc0c8db557f4de98e3e886a5ad8`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903` (16).

Z3: **unsat**. Query: `e6fb4e59a046f71487063094cf0814b9af268d6bc9f7fc1630c55ff90feb4d52`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 16

ID: `0faf948122960abf3575a953b49bca74f066d46735187179c0516df2530ea04f`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903` (16).

Z3: **unsat**. Query: `4156cb84936d41c39ef3b5d0e84cc135553c6d1bfb98a890e514508a940af657`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 17

ID: `f50b438ccf6d7b6e5030bfd65986084c58058306a4b337e5f3ca3c23fc5a9b69`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903` (13).

Z3: **unsat**. Query: `f8e0612fa8d6f9e92156c0734bbeb567913209ef68500bd1e07284dc84eb3a9c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 18

ID: `9bf99451aa2480defe976e5cc1bf387ff59763ef8edf5e7b53aca5ff497e0cc5`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; or ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 09c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `59f22a43dcaf9d88cdd87d5577021511dc99b7da5e5e89eaa8628f45b28deb3e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 19

ID: `af622274ef37f15c92489cb5793f8403de60c3e6d6d4cd8df2f45de6455fea4b`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; and ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 21c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `87e0fd19ecac92b2a14701b3d81ada6cb50d0ec59afea43191c10a2ff72619c0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 20

ID: `c4499e74322a7444bf6e4274cb8f81c122edc47cf35426b03c4bc43ea2b285eb`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 03c7 d1e0` (11).

Z3: **sat**. Query: `433c92bba58c0b6c844ac70b981c57af2c125e760df2e637f0021c8cb5d8e30a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 12.000 | pending | no |
| dx2 | 25.000 | 9.000 | pending | no |
| dx4 | 25.000 | 9.000 | pending | no |
| am5x86 | 25.000 | 9.000 | pending | no |
| am5x86_160 | 25.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 21

ID: `129a3fb2e182f12b00b73e5996d9f948a2a66fb84d110876ca6102a68d9578fd`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; add eax, eax`
Bytes: `8bc3 69c0ffffff7f 01f8 01c0` (12).

Z3: **sat**. Query: `b7721bf80206349bdf8e7d73bf4a31a2140a6d161509de2e790dd2c2d160f1d1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 22

ID: `6e7b0c6eef94ae6daf08f15cd6edf4dd322b3aff816bbb70d29f85b8fdb656a2`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, eax ; lea eax, [eax + edi*2]`
Bytes: `8bc3 69c0ffffff7f 01c0 8d0478` (13).

Z3: **sat**. Query: `dbb467990a77c4a5eb752af43c3f717b7e1dee4065475af62bc3848877f11139`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 23

ID: `d1a561f7811b99014ed359d59ef4a0474b0bdc537bec59901c8c4e69d0f70847`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; lea eax, [eax + eax]`
Bytes: `8bc3 69c0ffffff7f 01f8 8d0400` (13).

Z3: **sat**. Query: `21a2a257b3f95cb5dcae12ca30ca9a651292084ea75706abde53a54f407d9b54`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 24

ID: `3d38821dd33c964e1696c280278beaef32a0dd1f5f61b0de6312b7cec9620164`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 01f8 d1e0` (12).

Z3: **sat**. Query: `505117944a252689f097222fece7a7a28641e598f56172112205cc9cd1401e8e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 25

ID: `042f0dde86bf08f3c6775969416573d3ec49fdb86482b3617f50fc65fbf3721b`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; lea eax, [edi + eax] ; lea eax, [eax + eax]`
Bytes: `8bc3 69c0ffffff7f 8d0407 8d0400` (14).

Z3: **sat**. Query: `9269b7128b71b326d4cf871545a37b39d88886bb5f430850e8bd6c252d3bc487`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 26

ID: `8810657fadae4d9eca9b770db1e2deccb6b9dc531db436c11f12f52c89d9bd2d`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 c1e107 01d1 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `7df4fc7e11063d08fd4322b5927f586bcd32b64cb71ef27a7972f7105e7527d4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 27

ID: `8fd84a0467caa325e5f22bb6f7324379d8e966310abeba82c77a162a083ac65c`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `64cf552041c7633e0677c928a475f7cda1cbbcf158dc773f22617a7cedf17328`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 28

ID: `a2a92526f1c24035e2ce5d7b8a3cae7b06b761845df37cc68cedee8bacfb7552`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0a 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `2dfccd660e66142c98111c4812ef4b5f221c8b4b0bfa4c183f26df37da5aae14`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 29

ID: `8001a3ede4339a44a2db89aeb92d5e1a0b1d5378a34bdb861222d45d4c0ec612`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4a00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `8f737d7af9652fab5e888cf10c7692dfb2acd97f2264db6157745933577da9c4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 30

ID: `43eba9871a4bca24ea84c9fb72e4cb2b51a6fddaeb4a09eb81c90f10844c0db5`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bca 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `d08de795c763be7757a05350311442070528fa2e04ba4855bab1ea86b2f4c4b2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 31

ID: `e7a9227e6637a49420db396226817b115719f2bbe862ee0a7b75de66c6f0d191`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `bbc09faeec520f40bd11c60e9e23c271c51d633f414e93898296234e9c050dd0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 32

ID: `49eef373f897d509dfcd8ecefc61e66bc03d62f6cf65b5ebd566de02bd00c256`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 c1e107 01f9 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `34f5302261dde45bfcb80f0748fe0bfee8de395d4ab3a094ab1ff743906806d9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 33

ID: `0527aac646752272d2b1fa74956838ca23d5931466a35abb3cb4f8c2a3397f9a`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0f 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `1b58f5dbcd56cce08ceb63061ba72fa9ab97f4dd52e96d68c7c5f1b42a599439`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 34

ID: `ea43fc306aae1591d1a37463977fa0b45ca1f5dbf562d4d385161950eeefa950`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4f00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `2553af3d7527f97cdefc0cf8416dd250045eee600c0891cd881a2b9280f2fffa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 35

ID: `c6e84fea06ce0c0744f9969eccc09cdd486b16d5809e2a2a91f586ced5d3d045`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `e421018b94002f8fc02bc07173586ef325378ae9f1dd3f808b8a15990a482a1d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 36

ID: `8ecb62290a16a8c17e52f038318816be98ea1b23fb7fe29936f131dab2ac34e4`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 03c7 d1e0` (11).

Z3: **sat**. Query: `5895d9eea704fa23b10549b7730ff709c27a028c2d4575fa54dda87a2e34487a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 12.000 | pending | no |
| dx2 | 25.000 | 9.000 | pending | no |
| dx4 | 25.000 | 9.000 | pending | no |
| am5x86 | 25.000 | 9.000 | pending | no |
| am5x86_160 | 25.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 37

ID: `97038c3b99e4334bac0407d2b9c68328c926f50d4e384632240a9f5f4bc3ef0b`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; add eax, eax`
Bytes: `8bc3 69c0ffffff7f 01f8 01c0` (12).

Z3: **sat**. Query: `82d35f8386b826e98c4d3c55683b342ed207a52d1969fa32f89a38b94bfb8ade`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 38

ID: `e01db96546334a697463b86041c64143c2268fafc6eb7b1c9717b19a3c64918e`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; lea eax, [eax + eax]`
Bytes: `8bc3 69c0ffffff7f 01f8 8d0400` (13).

Z3: **sat**. Query: `8cfc71b1408c11b3fd9e6c473a0ec8b71b806bd7af26fa1bf1b236e7b649dce3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 39

ID: `6950af87cca4c8d140217da8b581707664155f91b97231b1a527b82da92237d0`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; lea eax, [edi + eax] ; lea eax, [eax + eax]`
Bytes: `8bc3 69c0ffffff7f 8d0407 8d0400` (14).

Z3: **sat**. Query: `5437c3671d27faaec4104ad4d72cf72976949c2bc85cc77be3556c54eec0567e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 26.000 | pending | no |
| dx2 | 25.000 | 23.000 | pending | no |
| dx4 | 25.000 | 23.000 | pending | no |
| am5x86 | 25.000 | 23.000 | pending | no |
| am5x86_160 | 25.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 40

ID: `6a451084704b6bdc94c14476430e2ccec0d43e602089c110cc896fa87ac24469`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 01f8 d1e0` (12).

Z3: **sat**. Query: `6896872826c8ee99b8063cc268b942427e1b03094365bae2a507119a2819ab4f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 41

ID: `c1d7aaa66565f50a9ada90f340f78ed2954b83052f624159fb6692d0916c07e8`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 c1e107 01d1 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `c4bb0a251bb35c236ad31d9f012f79bb37aeaa8cbb5673689d3865c9075790b2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 42

ID: `f1585cb952a602557dfd175f0d6f990723e17e542132cbaa1f9ab0049497931e`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `fab8c1a4b387f27936a293fc0ec761c5e49e61e8591b29213671802ef518cee3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 43

ID: `f5bda75cdd7a9b0e5dbe94c770294e8973206ea59f383e421db1a784bbd0fa62`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0a 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `a14894e6d3cd57392e88c8e5e33af2ddcdf92740da48d0b7c1af7c5e1734c95e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 44

ID: `d77c3a0d14cf872cf316b3ef0568f0ae684bf39bf6a5f3ff53c3785409b597ae`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4a00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `ed5fceb71726bc2c6642206526f4231ba924a9bc0b8ee78207eaa2c48c24ada9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 45

ID: `351e5eabf0e7a89651dc92afb5233a2ad854b627667e403327c3936b9e7d1cf1`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bca 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `6d22f002d620e0512190a41a06ab77e0f2a9800dff783d964f34c838afc8dea1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 46

ID: `d5e6ab84eac4437bc91204827f92b99441a8ce36d93f1e666e14185c53dba37a`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `c920062c265943f8e03fd137f1aa02bc063685bf321596a50a06dc12f0e42798`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 47

ID: `51e2bf6792e4d08f264197ca3e6acd8176e6a7b41dc41f56f28f845821f2f9f4`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 c1e107 01f9 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `ccc524aff4c5485c4e1dd5f58e204be0afe92d5e2bd618859aa2c042e80e5c0a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 48

ID: `ccc69dae14d122f66ffff31bfdb49dd31ee21e53417f083bff24512d2b48a708`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0f 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `3af1c39a0652ff9564f60b89ea56fcfabebb8025ac86131a06812fcff3606d84`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 49

ID: `9b9558e552ad0ebc8a2ec992428ceff6e4d01302047c447ef2a5135b0387c1f6`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4f00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `f12c8be4765ca8ceb8f399442e0aab82aedf875d8360d205375c6e337406ea45`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 50

ID: `916e660d3407383c2c3dd9d7602bb0278ee766fb3df31276a5a04095aaed93c9`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `4684f229a509d6ddd2ec45ff08eb16f4a0a58ae52031c2c0f364545a9b52ebe2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 51

ID: `1add613416e76f7a40c21acbc24b640518cda3640dd44467090a47b8cf70b563`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 8ad0 6bc005` (10).

Z3: **sat**. Query: `42b5fa2fc1fe44ac6590586d804b1500b582f1bb4f11ba2047bba3b3bf0d09d3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 52

ID: `a74053c17ca53689150ff24ff2e8d795f913942b30e2222980f347ebb4202988`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 88c2 6bc005` (10).

Z3: **sat**. Query: `4f8a45d8900651ca00a3d801f01b50ad21b2f6d174110abb9dec4763f8b1d58a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 53

ID: `0aa4ad50b7b7504db91d8fdd7477da8f3483f3ce04ef49c4176fb2da211d8096`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 09c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `e8fa69c33790d3e16023c84f9933595af3d22b689a7fdcf8c8588145efa5a776`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 54

ID: `e5c39842219c0f1813a9e86a0dac0188069e1e6bf1f1a5f0dea4038a1d031f6f`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 21c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `78b86b26e2c7aa2ba05f7680bc27152ee2c174dd17eac05b5aa9af1f1f426b48`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 55

ID: `a93e0b11ddda12de31b000160bdc5a31c5618ee2217b13c466a83c68ebd7a96a`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 8ad0 6bc005` (7).

Z3: **sat**. Query: `a6c480707dbfce549a82681ba0f94721659e5bbb1962184331ee73b06eb54c96`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 56

ID: `76cde7f31a3590c673e851f788752be4d6ebf088524d678275f89d19bfbc1d22`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 88c2 6bc005` (7).

Z3: **sat**. Query: `f5a415a7648481a0f723d3635bcaff6acfe1c3ee576c874682d807af949479d5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 57

ID: `85b10bfea90f2613fd5eeca83b0fc46c189171cddeae0015407eacfd85f8f084`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d0480` (8).

Z3: **sat**. Query: `5ff44f7299d1af522686c3709633c3529176951692ef8c329782ff6054bd6d7f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 58

ID: `ea884e7ed85612a6e3bcc576fcc5615086e4a16191f8db2ad342d1af4e4db4b7`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d448000` (9).

Z3: **sat**. Query: `3e0560ec99cf58a4c242608ef7995f2443fa33d7e79bcc79db3d3325e3fe951a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 59

ID: `8be4e2622b94fdd946b8cfe13d03bcea9f96ff78d6a619bdc2d357da53eb9625`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d848000000000` (12).

Z3: **sat**. Query: `d7afc02224489c37900e25bfdc605a259bb1eee1a8bcea7a6e780e02b4794d23`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 60

ID: `4028e4de0a83f03663da96c5940c8542f5d5528d761a9f67efeb4e5c011a9d82`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; or ax, ax ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 09c0 678d0480` (10).

Z3: **sat**. Query: `964d3b141044def0d39fdb1d675c5f745e2a18bb2f66fb8355754d43ecce6dcc`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 61

ID: `2d5df6ed7d3de1c0a533444a52384815ea8732eae5f0e6e486dbaed033e1ad41`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 83c030 c1e008 b020` (12).

Z3: **sat**. Query: `75d28a4876c59803f9e904609f701536b85ea8c9801cd67f0456578c57187041`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 62

ID: `b014a4c9eae7e459c88df915a27807a054ed2072d181b5d8ef7d6b09491b21ad`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; add ax, 0x30 ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 83c030 29d0 c1e008 b020` (12).

Z3: **sat**. Query: `5cbfa132041c3f142a20e08f6e1f90d874d5df035ffd12ab76f83969b4a971c9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 63

ID: `c13dcb8044323cd64d0d7e30f0e754d37603da9e286b31b0573c39c9c6fb29d3`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add eax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 6683c030 c1e008 b020` (13).

Z3: **sat**. Query: `d616a847d5877186d5480ed1a589d72bf70a6bf6cfb485cc048d0a8e3e8c9581`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 64

ID: `0e59cba237e8e9fc11107395124bf413e133a0bfb874b0c5800df77fc554b5d5`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; lea ax, [eax + 0x30] ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 678d4030 29d0 c1e008 b020` (13).

Z3: **sat**. Query: `68d4c0dc4822c296db79233f75447fa992fb2233f65e6c93c11822fe7077729d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 65

ID: `fa32144c70bac131f556fdf8fa655ab46881195e9df3d798bba0b3880f71ce46`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; or ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 09c0 c1e008 b020` (14).

Z3: **sat**. Query: `9286ea6e4031150efdf380ea669dba1fde8d442cb21b4a50daa00598e1f4b0a9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 66

ID: `efe0cec29ab3fbe3a7cf6b1fdaed56bf5627e53f1ffd18c14dae4920d990f589`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; and ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 21c0 c1e008 b020` (14).

Z3: **sat**. Query: `a5269bb96e9d20d12764c3d20f037118b169a0c0b8adba45b46db8d8612da6a4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 67

ID: `7d742d689cc9bdab022ae0f11d1b8bab8b0918ee400f20169945f773268fdc04`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `af8373b17b5e537b53220928547a3ce4f7ba4228ae4030d0aa6180d82583b7a8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 68

ID: `1702cf81e45f6d1af770818d7905bdf6f2bc3e3a474eec4e81330e47ffabe6d4`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 21c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `f19879813a4fd542d58b3e2bcb0e9671b86ef2ce23b56d2605954eb1db99e631`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 69

ID: `6c78c2b1070c947a18c6d9375ccf248eb017c2ee587e27383cd42724e1cf3120`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; add ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c100 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `e14f8b22624e905f1aff5f49db6c795d8ffea538d7f4e9a042770271c7a52761`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 70

ID: `e325736efa596d317e66d50f193b8db460067455ccb997158d40f68ac311aabf`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c900 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `f39ef93ee224663fd89d1a53732fa2819d5b1aaaa7534a08632ebbfb27509bd3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 71

ID: `ce4216dbfb25e1919c18027c88944d17847415e9b5ec03a4676f16ab43422f05`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 2 ; sar ecx, 1 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f902 d1f9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `b7f536bf48875e74c84e93f20d6c47e17e2571adca8e581a6bad87a9990d3de9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 50.000 | pending | no |
| dx2 | 45.000 | 48.000 | pending | no |
| dx4 | 45.000 | 48.000 | pending | no |
| am5x86 | 45.000 | 48.000 | pending | no |
| am5x86_160 | 45.000 | 48.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 72

ID: `af06a93bfaa1e1dbedbe5c2b117fbb05844ad23baa613ede7d8ad9d46e78f992`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d491f c1f903 80e1fc` (15).

Z3: **unsat**. Query: `9786b4e66b9bdbabca76c01507553c4b7ab85f7bb8c8b6f22f7fbe831c94e4a4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 73

ID: `c34ceeb5f0857a357c1abb307b6f7dcf03ef1c0290d2a44dc7a256f9f4fe00ce`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `2b6e94af4df2d493b0f49c9d6069b3009e4c75cf0607962da85a703e49b3b134`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 74

ID: `3d3b7eb9af7dd0ed6a9b4afa142f54a3fbf8c308a044ffeb4211e891741fdb0c`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `462c0708209e0b0652bb761aa4ebdea336a3d7c0fc6bcd1561b474d06d5a7e4b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 75

ID: `2f82f58d7a57a4efb616d352856289d906bbcc1a226a87f8190b50eb4ccf1746`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `42dbccf58e7ff79000b65ca644551a7b6565521e812eb34ef0b6afcef5ff8307`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 76

ID: `ab6b09107fd71f3bf460223806632299d3675caadea01e5c5366a8ed07485d66`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `bc7249f81f336c926e040bcdb646111532c49d214a990353e26e740e1c06d5f0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 77

ID: `51aa6cc99364c6432f73fbf8930e9da76a738823150580038f8b13fd037acef5`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `0457725013d4018a9d904ee37892e377c1385b997d8affa711cce8b360f5f85d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 78

ID: `a196196ade9e2e25725d34ec7d2b7d053f8c67a4de42d200788baa83bf477ea7`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `a3db0dfdb7ff96acc97c24104fe1f8102ea60039925d726117c305cb6140d3c9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 79

ID: `0e9b49dd665612d5be5d1b26b224f1aad85ce5819dd67339d13a69e3e2421587`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `a24e61b5f4633c2bc2bf160a48c1461f38e77b82fc139e12e3021d91baaa55a7`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 80

ID: `564b7a29efd3e6b3fb35a21664ae04080c0e688151b1062e8a0ed9dcc6f774bb`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903` (15).

Z3: **unsat**. Query: `34bfb9e48c281ce905ec9a488cebe2ab9c4b06b7e1e625648c7167cf20f212e4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 81

ID: `fad5a77139d27bc61863798b9d00148ed76c16095c9d36fd6f590642ad6d5c4a`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903` (16).

Z3: **unsat**. Query: `7d2f0c31c37ba7bc41f962b814b41cd74f14cb7e5798230b4e2de474fb7bd41e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 82

ID: `9400e5781c124a0e86d93524b73e2ab76291839b0b6ecd0c5aa6e6255b90aea5`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903` (16).

Z3: **unsat**. Query: `f33016502862e41fb39f37b8e59a10b31410b8c686cd2a54afe2171b832bc74b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 83

ID: `1b2d158991570e29ad29fb75406ef4a50f77a34c4effd092067906d6967f9ba0`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903` (13).

Z3: **unsat**. Query: `73ed85b51bba1141fadd014536335e62ac4ba0779c08403f4b5f56d9578ce6b6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 84

ID: `d163b064991329416f8e7784de0353464d1bf62d331c24425f7df927df546700`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; or ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 09c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `f764d81ff148533fcd0717c223cefe789f47a4f40f547e8b165eca63c1a653b0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 85

ID: `9b8f14b62ece530dd643c7a316601e9a1280c1f22037962fb9f57a8eb9e13380`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; and ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 21c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `53b8a9290e6cb5bdf7bdcfcf98bc176270e8620b082e0cc97be74819b93fc500`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 86

ID: `847a84dca208b0379b5e1d37af097c624e11dd2d48098e42968503808eac760d`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `39208fda6ff4551c660bec6cfb77abb176ab8bc04d631ea2012b7ce76fca6799`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 87

ID: `ab1ff0a0d80d9fd51b009fc7b491be4cef2ee528e48cc1ecdbc213e9095d2025`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 21c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `c127133ad84098541daa0a4af7a121d445364381f4d514badc4dacd7f0b98426`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 88

ID: `e75b2cc9b9fd626768bb5c556eefad943954b6d89d7f84da8fc48c779fb4e9e1`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; add ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c100 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `5cb6eb0cadf48ba27f3f62da002afd897af90eefdc758d1c3ee7663c2588fc4d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 89

ID: `114d229c80f0aa96c832cc2a5da0886a6393ed75a050be263feb0f923fff66db`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c900 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `b4fdd71f7e7935dbc6a6c2317df90e3bb2ce8a7b8c9ecf479d6ce0ad449ed295`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 90

ID: `69ee32e5baeb5e71a2fb883d95de10bc31f6008f27ea7fbe133ac2673cc0c8fe`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 2 ; sar ecx, 1 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f902 d1f9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `1bc5be6c831c04652f206758ff2e1bef6fe5413ef24573c1c8a9cedaddfadca9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 50.000 | pending | no |
| dx2 | 45.000 | 48.000 | pending | no |
| dx4 | 45.000 | 48.000 | pending | no |
| am5x86 | 45.000 | 48.000 | pending | no |
| am5x86_160 | 45.000 | 48.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 91

ID: `44fb5123a97c2ace6566416649973d5c231e83945266073ed46e22dc2be0076d`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d491f c1f903 80e1fc` (15).

Z3: **unsat**. Query: `bc0045b78e9bcd8d3804ef449acabce18a4b6ac4a9253eb35d48787e7f919faa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 92

ID: `a5d05e947260e503037c2a53d2bd0a285eab6b3e09ed5aaa9ad1c612ecc7ef39`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `cdd428a00126e171891e6bbf9f90eb7b08ced75f3585ff095b92d133c757af06`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 93

ID: `bddc4823fc1bae4378a17b7847aad66c2b25e00c2482f8606808b47a084cb720`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `12723e13d9365c97e417856c83f49ae7d17a8b89cc56080570289c45801d5ed9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 94

ID: `7f1b03b11face6d20a2d3ab4491e533dc5b02ecab9cf250865b8eecdb8993d7b`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `326887e82ac433dbc79e2a32da756d74e73a1889e4bf2ff34f515dccbbc91324`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 95

ID: `eeb46bd575f84fd754bd578290bfaa35022f3b50f60fd8af144fb953e293a285`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `f417efcabd16c75bbee2d035f7ad49fbc5eee591ed0ace883b315f15fe70ce01`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 96

ID: `07cfaea73bebb097f894925ce29a835bc8c235a9e2629081ad570ba23a346b8a`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `b6ab8b9123e2d619df8434e1505d6f26b8fc4566face0856aa3e7a2f8fa35ebd`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 97

ID: `9a96e18a62b597818b56c0762bc867fa6cf039c97c5c372668a6f825cdb9cfe2`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `0116457187d27917d68701e47c917a119e125df7ac3ec9f2313717d2f313b94f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 98

ID: `9db59faba16c365b1b3357b99215babe262ed3edde3c0caf8ac37c04d1cbb5e6`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `f0c980bd8303d87bf6a0b7df74c07fd3b98cd289bda2309d0b883da1c2adf896`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 99

ID: `6f1d9eead656ada3a7be6943b64f4fb54d40845c55a419fb2c3a7cacd1872ac7`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903` (15).

Z3: **unsat**. Query: `bcff40b9c3096086beda347346fe6a743a9146ef274e4874e395571f1cb0c13f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 100

ID: `092f78d998ece3b7f3c1ad336a0614236ab0ec8bdf7f460c95ff3c593863a24f`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903` (16).

Z3: **unsat**. Query: `0bbb4eca571c0db9c91acff6028ce758b4c531ca4960e2ad5cca61b08b4c71ab`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 101

ID: `333991b1d47eaf5b12cd288f7eaa5924b851d98d4f83732acc6d756fbee71ffa`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d0c0d1f000000 c1f903` (16).

Z3: **unsat**. Query: `2d548e8235d7a48a158cb7828a1dba77f7ad2514c165025e4840aa18538d3226`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 102

ID: `fd9a0eded2536ac941930483868109b5a6c0dabd3b73173eb362fd757edc32fb`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903` (13).

Z3: **unsat**. Query: `dccf10610fd148982d2edcd3f40081ec0d5ce14a2c1758ffe6120323c10bd486`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 103

ID: `611a3b049f9f7223989353a7ed940597e2e5de15fe45f245458f65531659e6c0`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; add ax, ax ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 01c0 678d0440 03f0` (10).

Z3: **unsat**. Query: `745d5ce3f7339d987e95bd394b63a644848f42880a67da80f85d7c50cc7e45ac`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 104

ID: `2c3d2a8064750d5a6e6ed8ee67e4cde5747364c9dd60217544ff8af56356eeab`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 01c6` (7).

Z3: **unsat**. Query: `5f0abdc8cf1d9e38d09266016faa6fe3bcaa5f089530e1382584e5bbb0d9d44f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 105

ID: `e3daaabce0a7d7f977081220fc2397b827c57a02705150162a4e70fc1b3e24c7`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; shl ax, 1 ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 d1e0 678d0440 03f0` (10).

Z3: **unsat**. Query: `d77a1c2dd30c03bcdde0955f8140d64a1b8f3352df075f2c36ce79b3473fa28d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 11.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 106

ID: `0169249d69e7e2dab26a5364ad7cdc39754f789f4bd2c2570e16e5545863bca4`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax] ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 678d0400 678d0440 03f0` (12).

Z3: **unsat**. Query: `2379ac7b4620ada718eee264c42601bf35845f3348f4fb1adf39838c59213a3c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 107

ID: `4d9760eab268f1b3d05067768e1ada8352c0f3def8c4f7291352f304796df14e`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax*2] ; lea ax, [eax + eax] ; add si, ax`
Bytes: `f7d8 678d0440 678d0400 03f0` (12).

Z3: **unsat**. Query: `cc40486226c9aab22ef2ab51d0c3b1cf2bf64ac59e691d0fe5538f292e9baf90`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 108

ID: `a3051c489e9c55891674bafdadc1af61ede3a8c9e6866ed139b27fd838160299`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `imul ax, ax, -1 ; imul ax, ax, 6 ; add si, ax`
Bytes: `6bc0ff 6bc006 03f0` (8).

Z3: **unsat**. Query: `266abe88a5116bb720480b75e7219e417d8378d87dc89debf637137dc181e927`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 42.000 | pending | no |
| dx2 | 22.000 | 41.000 | pending | no |
| dx4 | 22.000 | 41.000 | pending | no |
| am5x86 | 22.000 | 41.000 | pending | no |
| am5x86_160 | 22.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 109

ID: `aef9a920ec6f93b25a2c31081f542acdd1cf5454be227a77822bcba1e3252df8`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; or ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 09c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `f4fd7a5177e4dc005e3dc0124f6f52ce606cb90c05ff76c59e44e318cd14a4f7`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 110

ID: `3eed748af4227d2edb47f01b7dd07a1aa45941ca53ae98f17a0000e07814dd1e`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; and ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 21c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `852014efbac9b70a207e37c77e2d3433eb78d8251bccf9fe0a739f96f50b09ea`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 111

ID: `778002a0f8f123cb38b43e56296cf234434939803ee6f867f19661a2c5922421`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `dec ax ; not ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `48 f7d0 6bc006 03f0` (8).

Z3: **unsat**. Query: `b2e717368b2dec4bb9195526a0f4fab2dec089cb72f168d791c7d8820e6ffaf0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 112

ID: `b3dc9a97aa03fd4914d859b4f2bd725dc26d53e24d02c4535e8e27509929a003`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `not ax ; inc ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d0 40 6bc006 03f0` (8).

Z3: **unsat**. Query: `c307d56e27425a0f7166a9054a0b0f1891f074cf12aed27e997484b7d7f27d12`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 113

ID: `ded231675fa5ee92254f2744fe822ac737ab06b1a136416786a5283656ac2b7d`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax`
Bytes: `66be000000e0 6621c6` (9).

Z3: **sat**. Query: `d448d7d3fb52e82d5f8d423948e781d4d1238f2e4fb869e6b78e7496a34b58d2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 114

ID: `99796cca297f1af4f67e37fdb84cab5863163dbdc6e2be8df1a71661f7218dce`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `6689c6 6681e6000000e0` (10).

Z3: **sat**. Query: `3434c7debd32fa567d65eb1b0fdeb4a8b76ba6f95b20e175e03739d8942e2fad`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 115

ID: `9b2c9e95124c197283e7885711e2391596acc4d3f86a8e486c5d38241ceb96ae`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `668bf0 6681e6000000e0` (10).

Z3: **sat**. Query: `c8778139e23066d31f9d9cb45b76dcff42fb76cbdf563bc1c30e7e7675dc8447`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 116

ID: `0ca6387700b32894220234a59c46c0d21dec66ea69bc0938ba8813f2c5775c6b`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax ; or esi, esi`
Bytes: `66be000000e0 6621c6 6609f6` (12).

Z3: **sat**. Query: `060e4e08eb690a8017fe824002cdb6bacbf383d0a1a923e51789a186cfa1a007`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 117

ID: `9e00470faf0180ae00d94e96b599c25f56c7ef911b3c09b835868cd17d389c2f`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; mov esi, 0xe0000000 ; and esi, eax`
Bytes: `668bf0 66be000000e0 6621c6` (12).

Z3: **sat**. Query: `75e85a6728131a1e89620e2053fce7c7a91cfab831aa13c10d52d94201c5879e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 118

ID: `6012b8d35dee24c0292e2a43e83a83694714443576a04e76314d23dabba2aab5`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000 ; or esi, esi`
Bytes: `668bf0 6681e6000000e0 6609f6` (13).

Z3: **sat**. Query: `cc57b1a85dc5801e4c219d28521e7bdcce8652a2958865e176437e9ef4be68f3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 119

ID: `b171bbdeed0d7c19fe6b60c79c22c0eb4150dbb6837fa5c0fd052b043c8962a8`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; add eax, eax`
Bytes: `6683c00f 66c1e804 6601c0` (11).

Z3: **sat**. Query: `490031c0f6ffe2a4de8384e9ee82ca6c30c42dbfe40e726ab980fd72d5bf4aa5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 120

ID: `0e4fe10de6acba5585172ce84f0b7bdbec4b99f260006e87f3db7917b0088afc`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; and eax, 0xfffffff0 ; ror eax, 3`
Bytes: `6683c00f 6683e0f0 66c1c803` (12).

Z3: **sat**. Query: `f3024758c5a9bc329dda6277b06198c292616536a64236eb1210b38d2e6d2d7a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 121

ID: `f57444eab29099409331db98d27093ed4231a42c3cdb17670a6c44c20a6b5b46`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; rol eax, 1`
Bytes: `6683c00f 66c1e804 66d1c0` (11).

Z3: **sat**. Query: `890f3ca6743fa04523f6caa0ac5fba50f627037755fbd37b6c531236b1afd283`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 122

ID: `257ccea47678bec0ba2d8c092a07a2f1f10ca8e29fb95627da80c7172829aed1`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; shl eax, 1`
Bytes: `6683c00f 66c1e804 66d1e0` (11).

Z3: **sat**. Query: `ac92140bac82e2c0a3b9308ce141974a74c7f131334ddb3dd24f1ebcdfb54fbf`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 123

ID: `48ee37b3913e943c3be39ba8422799f6012dac883533edd350e36c221cd8d199`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `7178963b13694ddac9f37cac216e28695d00d7a1e231a77c278fcd87d5386599`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 124

ID: `705b503acfd74dd6f89728a63a1e6fbe2d91d0550ed7fbd5ec8b18c4d9cd5f99`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `77714d3bc4d19c08cdf4263a5bcf5616d608f5fe723ad1c8cba032dd3523c805`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 125

ID: `142849ddf0b162f8e6ce503cb03c663ccf13d32ffac8363d10a3ee0fc589ce3a`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `71bd79970abd18aa95fb6455aa095b8cef37d3340896e8f4fa9c19ab1f968fcf`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 126

ID: `1d61e136b4aa2c56725d6556ab2c69e6d8b7be7151414f0c044e344b79d17b44`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `b412c9f4c2f774f8b9eaeb9597f29eabdf905c862d7022a138018beb14823abc`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 127

ID: `cd6d7a580e1e9758703e518fdd0df4238bca5c57b857ab7be52df98aad211049`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `47635830cfa1d281389e607733df64e8ca3863001e020e1ccb1d861212a26e7a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 128

ID: `154329103b847cc6ad77d6bae1f33dbfef80f17baa2bc2177bc7ad30d008a0da`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `8ada6d44ef7d9b06a41aaa42cb2ef2b4b69ea68ef11e6352e81e4887d6d4f4a6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 129

ID: `1c6a154cc3b2ff8d796f32fca51a0faebab45b8e11034ecdaa6b90d770c1bc24`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `0a12fbf2135b3232be20d9d6f08d25b087b6721a829b9a98082bb5fb86242cbe`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 130

ID: `e6a17316895f59660d14ca9973d9a3ef2de202519ca5de7d0e092c7ffff3a767`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `74ec7987619120d06ee01d75c095773950fe00ef216d675d6cd18918b366a889`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 131

ID: `85e86b517ea0767282b51972c225c69b4a154ac2b426ef35122252779388f4d1`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `02962e832c2790c8e54d1381954075ece34573e0106a4dc6d0ab740ba999dbf1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 132

ID: `944a4ebda51f295d7f5e9b11ad0ba8e6a9dece40c3fc942c4cb8916e81a1a61f`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `5269eeee31687c163a8f4fa5ae56b83d9439605f02a391db8ab17250afefaabd`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 133

ID: `f6d8fe5fba8ae99a8de09e7a4053f0423932f1206428c9d91b4e4177c1342955`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `8008dfae13e6912b36e094a7be826bbe331964a90dce9034bcd1ab66cb844e8b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 134

ID: `48275961accbd2b8d84023acddb5579aa5421e3c307b6c0eb2b759cf0a6a7767`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `f99b260155dd933c8d447649041c6b7d1b9f986fb65898ada7e4ecb22ab12fde`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 135

ID: `1e5af3fde7ff4d450e2061539b9796074d05fb2d582b07f082926b02237b91c4`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `e6e751f8426cc1f316c20e6e78df439091fe8844d74c912ea5cec0e01294c779`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 136

ID: `c2563e5edc54a6be452b9bf49478eb34d4de70363547fc70dd20630f0dd66071`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `0dd4765a6f2bc75d9b8adebb34c7f81ef75838537c595c6f95d3aa2f4210b1cf`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 137

ID: `ba5473ea8242565a1430bbcefaa1305e42c775bcca0d56f67493a92b5ec73f96`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `5a302a6e23eac18913e58b3cf8e269a08ee6309a9942c0720b3bc8d9ef4158b5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 138

ID: `a973e3a598b83e7c951c7d38a8816dbc8dcc8e695ec14062cef5afc241e4b9a8`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `72cd562caafe65f7d103274b9f80029c1b9e6e4c1ac9a7b51872e2e459d13136`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 139

ID: `6fad8ce23b74b88f418762bb343c1d9f950f99cf2210197b70ad003548668ee9`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `7be9d19ae7e66569ac66f1b1dcbef6a9e30ca7123a6dec8af84639a9459e4fa6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 140

ID: `7e62e64e86aa3aa99ac5d6d543cecd65859ae21da13006c9c9e23c3895f96291`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `f1bcadeb32b62419a947e66049399f88cf99d4c1e81833acc504980608436cbd`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 141

ID: `cd8b49b63b974f6eb3adace0aaa98630dea7475a15010d0be39a24481460008e`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `903b2d54e675de63cbfd990ffc7e78e1a3150bab6d3dcc6d1a5559c4561e1ad1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 142

ID: `dc3da231410ab53a4395bd7eff2e5e68e2e3b36efda1e5fe42d38f88e98eaf6a`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `83b017ab6717924fc152881249a0678c1e3b700e2a334aaf115851093ec8c8d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 143

ID: `4862d519f71d57f54194c49a48fc5ef5e1291514146aae94434eafa916b1fe70`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30`
Bytes: `6bcf0a 03c1 83c0d0` (8).

Z3: **sat**. Query: `3a803ccba22e1d26f37a6066b6a2de7091fd7857df83be89220e2e22d75772ca`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 144

ID: `2f01e260af2fa457079e17284a56c3075c27f102e3988ed8ac4137726f5d561b`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d4cff00 01f9 03c1 2d3000` (12).

Z3: **unsat**. Query: `1c473419b734644c4599c859f2f79b7890e16d44b5f595233cf4172e4dba2c77`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 145

ID: `c883bbded15b21d07da295a879932fe55eb67b6adc31e9693c02d5cff19b3d03`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d8cff00000000 01f9 03c1 2d3000` (15).

Z3: **unsat**. Query: `305258035771ef9e3c32aae763ef3f526e209a42a2961dd970103bfa3e76cf1a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 146

ID: `bdd42a3a19bcbbbc78b42889eb852835d160b61bb7ceb33572e25167546d6823`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi] ; lea cx, [ecx + ecx*4] ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0c3f 678d0c89 03c1 2d3000` (13).

Z3: **unsat**. Query: `c20c144f73ce1949f3f467363ca4e8d573ed622ad9465e9371cb69bac797c8a9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 147

ID: `be90095be8987f76a494bacfa527f6239f4afebc342b50de14d2abf0e3e3a18f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; add ax, ax ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 01c0 678d0440 03f0` (10).

Z3: **unsat**. Query: `80210b3a40fcdea7ae549c41bd1636fcc730e99b52feff130c803d9644c60de1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 148

ID: `13f847abb8829c1fc336820dba98637d8b03c1f60be67545db9d01d1e5a388e8`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 01c6` (7).

Z3: **unsat**. Query: `4f77bb1a749fa061d02e19917f68ee166e4db28f433988c90ed6732d1363a34f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 149

ID: `15338ed24b64b3faea39ee280bcde9faccce86c6347455f5fdb10853fe70a95c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; shl ax, 1 ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 d1e0 678d0440 03f0` (10).

Z3: **unsat**. Query: `e70b8dad253a4adbcacd8f0c9357808f3a208eb76f4ec5337b187314b90ed423`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 11.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 150

ID: `3b4bf5971c0a5a6ae6b05271f547ccae3bc7a9f8a4620ec5e3fb4c41f8abd4d5`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax] ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 678d0400 678d0440 03f0` (12).

Z3: **unsat**. Query: `53aee214dc79f5b46d458cdc4d3ad126f9fb0eb950628857b2f0fb83ecccae26`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 151

ID: `1f0be9fa1c218d4fd05a46930aeb0489f111a2f7870d01dcbec606deb91613d2`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax*2] ; lea ax, [eax + eax] ; add si, ax`
Bytes: `f7d8 678d0440 678d0400 03f0` (12).

Z3: **unsat**. Query: `88f1daf5cef396639d9338c60a4568580c4782730c1c660bd6bace5799f700bd`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 152

ID: `03944c7f2540c0e11b19222454fe6dffa52291c7f202b8510398cfeaef70ea6b`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `dec ax ; not ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `48 f7d0 6bc006 03f0` (8).

Z3: **unsat**. Query: `52e4a5f606daf8d4bd90a776d8f03cd22fe497577f9d54e7c2859a737313a4fe`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 153

ID: `dec72137d611e5c45abc960877677bd86036dd314c68e99fc79b09c31c23ed0c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `not ax ; inc ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d0 40 6bc006 03f0` (8).

Z3: **unknown**. Query: `335d19e24eef8686c61c1d09b107d163b63be600b99d4b24c4729c29e17d55d5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 154

ID: `101b53f8a221d904b44d1fdf32b2a33729ebd33ec84856f6555010d2f9f1d560`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `imul ax, ax, -1 ; imul ax, ax, 6 ; add si, ax`
Bytes: `6bc0ff 6bc006 03f0` (8).

Z3: **unsat**. Query: `88052889589bce8afa2ce58adaf09d5ea0fbb5163341b371f8ce7e08f62399ea`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 42.000 | pending | no |
| dx2 | 22.000 | 41.000 | pending | no |
| dx4 | 22.000 | 41.000 | pending | no |
| am5x86 | 22.000 | 41.000 | pending | no |
| am5x86_160 | 22.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 155

ID: `6daae14e35f0ece1827adeef0c27e097966bde9c48fda91257a12ad68628d3d9`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `dec ax ; xor ax, 0xffff ; imul ax, ax, 6 ; add si, ax`
Bytes: `48 83f0ff 6bc006 03f0` (9).

Z3: **unsat**. Query: `7012d83ca5b5bf370a072911b7f2a3124501da725044f75530b9523d051839ae`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 156

ID: `3b3cc4b9288e9cef8c5ef9875fff77485bf982c09bf2a5eba8eda049f23cb55c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax`
Bytes: `66be000000e0 6621c6` (9).

Z3: **sat**. Query: `fcf9b240322d3ed9c74ece38fac423f477dc1d138f9354da4f42862f71756668`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 157

ID: `fa65ad51d66a9c1cb8d144d80933fb22d44e49bb69927edf4396077b0004bb6f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `6689c6 6681e6000000e0` (10).

Z3: **sat**. Query: `aef55840800e7734515edeeb6408414345d43280a7e7e6ab1d96a7eb6709cb59`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 158

ID: `f06bc478419fa34492899b22e8b2ac527cc4b88a46bfe368b7475813d94aafcd`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `668bf0 6681e6000000e0` (10).

Z3: **sat**. Query: `a2be3a6eea505caa05ecb460636ecd66a96ffaa8c79bf8e1aa3dc29072865be0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 159

ID: `35583aee6dc3705a471d38b371ab226c79997ae9ccffb5dcdda83b202e3a48fa`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; mov esi, 0xe0000000 ; and esi, eax`
Bytes: `668bf0 66be000000e0 6621c6` (12).

Z3: **sat**. Query: `196e83483861cf13ca630efd528022952cb7dcff2879f58af3996a81834fa91d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 160

ID: `95f3cf7aabbf6061fac3a86963daad8222244d958bd294478607200d733c89b3`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; add eax, eax`
Bytes: `6683c00f 66c1e804 6601c0` (11).

Z3: **sat**. Query: `ba7d08b2947999612c610cc4af0f92cf229951dc1d59e872c3e3c99780208274`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 161

ID: `31c561ecaed4e7ec694e5c3af0096c75b8942ce9f20fce1eeec5c4dd1593603f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; and eax, 0xfffffff0 ; ror eax, 3`
Bytes: `6683c00f 6683e0f0 66c1c803` (12).

Z3: **sat**. Query: `5768ce48d2a77c34cda8dba95e901dd3e938e99ed427adb4723c9556c4883261`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 162

ID: `9041076220b662a7fb3e1ee3433e2d89aebfc2ccadeaf3f4d0ffab5be0482798`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; rol eax, 1`
Bytes: `6683c00f 66c1e804 66d1c0` (11).

Z3: **sat**. Query: `c091b8630d9d6c6d3b10be21b42c783b3c7d1b96acf26900020e41216a9dfffa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 163

ID: `fd5bdb322bb090a523a836b42707e0d9826e156a0d4befaadc2e9eb3be9e9544`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; shl eax, 1`
Bytes: `6683c00f 66c1e804 66d1e0` (11).

Z3: **sat**. Query: `03b70d81ff884a597da2eb5d98826ebcc594a683670930d2b20773569220f4d3`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 164

ID: `eed0f98e5844fbdd69dd6dc95614e852e384f121b5c764198f0e30748bd29639`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `84869c56b35a499a2a3b424f1f279ef9a10dab4f659ed8d0b9827043fdcf4329`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 165

ID: `1dc62d7fc0dc94f555c07070375a43507a8bfedc3b56f0e57a2117a36f45c117`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `624e2acba91755676bea3460b8083e21d6641b0209ea10fb1489a1b149282004`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 166

ID: `d19b324aba9edf1c0095971e101323d8f5a6c68692687e2ce8e94b3e083c20bd`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `54b04509cf3486fb56ed58c5ed129455c6b92a1aee8fa403d936ca9df500c1e1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 167

ID: `5e522e1c1274e39b04733c229136d8767eccab6345295127f4f3ad5a7c4b012e`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `a8d3d4a09f62900be92bc982590302fd20ff2f0a710c2932023365b9bb87ca42`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 168

ID: `c50dbf03b41b53731784b87f965d57b7a3089a18c4b13883fa9ebc4d8f574a26`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `fbe967eb1b0ef007a09ac984e1fc8663efdff2272aab76b0e36c217e1c8ab15c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 169

ID: `8fb8bb1ef878e16455fd2b8f9b3a528d389751ab151edda678092615d25b4fd7`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `b2bb0e1c3ee4a2413fea6c3749db8d79afda6a0829dd9fddd336f01cff50d0a8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 170

ID: `797bbee935a046ebd4c08b27916865acd15df892dd653b5a5d480a9a5241887a`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `2d1dd2082a211a5e5a57624c3a6c2caf9f5c70b375a828915957ca45dcb5481f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 171

ID: `7c6aaa0aeeef3bf37aa5ba151131b04eb96391cc2b785bf1b6bb633ea8bb4d49`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `4e8453d83b9f9a3221dddb61606d6963201ec960b2d4faa4b4157e9a061e07f1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 172

ID: `302752481e1ecc69224af390d5d92b6062a06d4b41759eaeb244d03edd1bc73e`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `0825898724a1ccd0e2841fc36f21da2932e7e49d05fd7dfc001bb13d7c5c0730`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 173

ID: `341e5666a2977e5b6b7aaefe07b561f165dd05d6652559d0d95e9cd90dd13a8f`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `91c7f5c826220d03a392b9d93437d6d38157e214cce0cb414035d39a99a7ae7c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 174

ID: `e69df7272b751f2ef14f84c61d4050b9698ba74b0e753aafb8c55fe6aa573554`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `15bd6d405cbef7dbcd412133293e16f62facf78512d5939993ca596783aebb37`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 175

ID: `380e873c3554971e1237f3aa8a0faf09af880dd7cc88ac6043b55361d3d11316`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `b2c7cc8cb34e2f7f86ec337178ad361160195bddaf7ff0cd9958bbcc2a924c89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 176

ID: `fab442cf0dd1c3cfb21d9ef7775d8e5c4a625c069bff4e59bda710a53df66d55`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `3e469470f052cd33f9443f9d6793da4b00d9996edb78774c47399ebd8de7a51a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 177

ID: `429bab383549f48416cda139b488238a82a8f75dc978dbb9dffa0723364896ad`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `b2cbdc90112d0ffee2a2998db201fd7c2f56b69a0e9179128470498f3b386ba1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 178

ID: `b0836ccbb4ad75c7f3abfb560505674f06b318de5270b1bd75fcf6743fda12fe`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `1eda14370771464399adb07341d66bf79a06e9b5198f435a52da9fb74b6bf483`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 179

ID: `d14eaf854f17ec41cc7cd0448c174e8c33a87821648c12d92f17547e3fdd3bd4`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `1123d44ce95614749e2cf8c3995e4b89361c08c680fa4ca2e608c420b337c406`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 180

ID: `0960603538e2922049d4e25b562efaf67bedb02600d919970670df67d7c182b5`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `b9990b74dd7f4e91351992e7c896d932b2734467fd83aa741cc84010e10bdc35`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 181

ID: `ffbb519822758ac97853d08a2c7774a0e0059493147ea0b03fae34e973aa77fa`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `aa11176557cfb290db802af8d7f34315fac3bb5d085f78cf1e7e535933cc6ebc`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 182

ID: `f1eaa50581e0a49ac0aec357ece4b39f08fce4b3d0189eb859f4c0da2b1523e7`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `5b57ad56f84cadd69589f9a7554485e0143b53e43d0c629f897f3a7e6f14185c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 183

ID: `8bee8a6a11893ecd863cf8816b17b37a3bff6c8466610089f9a59623d71c1f21`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `f927b2be4da296a148eca215c5e65133f86a64d3c431673ea0936c692b357aa7`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 184

ID: `80843b879d7f1f41bee4cebf86a74baafa7aadfdf4fc2be4c5c48bd9d33066eb`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30`
Bytes: `6bcf0a 03c1 83c0d0` (8).

Z3: **sat**. Query: `7e26cfe63ae7f1fbf9eb880dd80fda27c843384d5c71687da940c5d00fd592f6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 185

ID: `c27a3ea7399245a2dcf56e4d758d1f933f9b164c2e4172ce4faf44256f1daf2b`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d4cff00 01f9 03c1 2d3000` (12).

Z3: **unsat**. Query: `a7f34cce30c9745ba99f6f53821e148009744c8b4c68d2dc65ea7cb01556b6bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 186

ID: `0c83b3eac45a35d7f30c03fb9f6848707e0509a1850989fac39e319b26b28a27`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d8cff00000000 01f9 03c1 2d3000` (15).

Z3: **unsat**. Query: `45a7d95430e7a7fda7a23de9e04822b1004fbba4d9abdb32ff0c7b3954a0df80`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 187

ID: `f1bbaac3a5753fe1845a603acfa35fa58530671b893953d7476dde918451c9c6`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi] ; lea cx, [ecx + ecx*4] ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0c3f 678d0c89 03c1 2d3000` (13).

Z3: **unsat**. Query: `ff5941470b3f8e7f0f2c72ec4fef639d415ad171873c5860b3449ea289a563f0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 188

ID: `87f26b6f64089a7540893df74c94e7eb362fd9b027c07117f463ca3125b852c5`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 01d6 f7ee 03d6` (12).

Z3: **unsat**. Query: `457872a6acda1e699c3252353a2d78800fe6a7b675a75a641cb928e8d3dfbfa9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 189

ID: `d40ca5274a61ffc87860cf92ba9b0bceaf1604041351d09d45664e1f70cfd411`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8db41600000000 f7ee 03d6` (17).

Z3: **unsat**. Query: `dd9989337a3dce3f3767a2aed0a404d4f05310d5f4dd6bc1cc05d5fc2d21e01f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 190

ID: `9b1ecb1e524929db55e74739b80d0aa50acb1d64ad1c9e2317f800278dddd4eb`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8db43200000000 f7ee 03d6` (17).

Z3: **unsat**. Query: `9358a9aef65a0a7ce71f47a52c6a953c4533bc453585cff5c90bd8d5d504bb3f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 191

ID: `ac7e75a011114e9e504bba49c4327457c49c010635948b4af734b066f4c7c825`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d3416 f7ee 03d6` (13).

Z3: **unsat**. Query: `e3c34a4829b86dd4c928a06f0aca7a5e0a7357c8f7148879e2dba554fb908d47`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 192

ID: `e0921bb4c0049cac1b96cf86462a626a6657879be21170c5b9b4a3c804d7f31f`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d3432 f7ee 03d6` (13).

Z3: **unsat**. Query: `b0c4ef6543ad4da9721152d69061dae8511868386eb7f0dc4bb859851398983a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 193

ID: `3520f67f671c05c4c1f6fa5629b4b48d2e80a1ba97ace12daf2cff218c0c4924`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d743200 f7ee 03d6` (14).

Z3: **unsat**. Query: `9716dc42b2f0bba3114c26eef7db41024d772b0839de3742f499d27a1faf0456`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 194

ID: `d3b8f705064c80d4e7af1eb9a3e05715ccb39ca780ea93d69ac6d1dc020075c7`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 01d6 f7ee` (10).

Z3: **unsat**. Query: `dd98a3e74b5efd3ca729137b514a3f776b71742d92b002282d78dbbbfa71bea6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 195

ID: `ed1f43a58bb1cdf58623dbf4325a7e496bd168e5ccc62a21bedfbbc734462224`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi`
Bytes: `69d2f0f1ffff 8db41600000000 f7ee` (15).

Z3: **unsat**. Query: `95fc9d47e896c98f91bad12fae16457d650f66c50fcb8fb752880f5edc8a2cd4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 196

ID: `8c2e954d09431894cf7255cf250ece7d1dc282f6a894b5dcead8fd60c5b717ab`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi`
Bytes: `69d2f0f1ffff 8db43200000000 f7ee` (15).

Z3: **unsat**. Query: `1af305b7b6d6a714477c20f2de11c54402e4ce96154cfe0d167d105e6db05346`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 197

ID: `af0a77952e73a6ee312d09196a3edf9181790b4aef764c2eb23d95ad50f2b866`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi`
Bytes: `69d2f0f1ffff 8d3416 f7ee` (11).

Z3: **unsat**. Query: `7c99ce3b14498dfef05915ec72cc1dca7195e822c06ac6eaca9cd5fe612d6ddf`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 198

ID: `7baa207c99b9194c575fafa2a951d4e975882ace332a22d17fb9bd5f5678b36f`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi`
Bytes: `69d2f0f1ffff 8d3432 f7ee` (11).

Z3: **unsat**. Query: `e5a11aee879e11ad61c4fc6668fe531e98cf8fb48aad03c6cc125d0896d93d6b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 199

ID: `132284a7b2e44b62849964577a48031466517b22c3a2af47467c67708b007d26`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi`
Bytes: `69d2f0f1ffff 8d743200 f7ee` (12).

Z3: **unsat**. Query: `dd7bc5d9e2d85ba44953a41ab2747c8020c90f43ffe5f4b24cde1fa533acbdfe`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 200

ID: `bdcc4ae7c8f190ea301f5a6ffbb487b3162730c87943fb541cf53073e64d4ff7`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 8ad0 6bc005` (10).

Z3: **sat**. Query: `bb03877a6b994c7b3b162f79b3d3515275d6c2dba0487e4b56f747bfb1cf76c1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 201

ID: `297fecb139a6fece61756146f4dfb0e68d2bc8102977884c8b86760443e56f86`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 88c2 6bc005` (10).

Z3: **sat**. Query: `5046691cfad134d08f34da6334e73909919ef8a1a734cf67ba8438e4bacc91ee`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 202

ID: `2f7c4436799fe18e29cca0f1728480f036f35bfa906f814b3445fa327f877ccf`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 09c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `6fcadbaea3f658eb8c32b6c0869321c468975e34fd6a930ac44917d9bbfe3458`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 203

ID: `d9084753b67bf8c8c135148275f747e1c7b8c47d5c8311908fbe12d78457666f`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 21c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `135ef1dcb900f6e6565a73ad718c070753de4325ef71f4fd9022074806ac49d4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 204

ID: `7181b2b8f0eda4ac3a415931b562ce933e7c2dab75fe5a19d18cb6b9dffb0ec1`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 8ad0 6bc005` (7).

Z3: **sat**. Query: `55a4ad3cf4451dd33ab3db0077e74d91e68d0b9fdce220b908dd15d52d00a246`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 205

ID: `7f8df5fc8445fd3b841029113c7cfcf91b716e14061126739be2e9eee347daf8`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 88c2 6bc005` (7).

Z3: **sat**. Query: `bb30bfdcfd4cdaa9c6345a4abb0cee5837ea7d00810d83ecb9f164956b623636`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 206

ID: `70c89a737fbcfbff25de1700ecf965f06a5743d3f95d43e76cb78c505e7f45be`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d0480` (8).

Z3: **sat**. Query: `18f29ec9b8111e414300f6bdf3c9617e7d8d3bd9c3950ff2b2283bf3111c3129`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 207

ID: `6b2863aeea173ad731568ce36e07a3da7d86644083d1f8f325b4913b92dbb52d`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d448000` (9).

Z3: **sat**. Query: `b1ccce73c55eac3e36e9842a55613e4b39aad572eee719e793a9ee57ede17957`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 208

ID: `fcfa5535d8571f0bf09316e55d8d99a3502b15c20391bc9c52d490eae02b5686`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d848000000000` (12).

Z3: **sat**. Query: `0348c0be69290a2b44044e6d4730cac40bf069b7eaa428ac296ca9503d03f7d5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 209

ID: `4f6f53d8d9054b4ad31f26d45b8e1c48d557ba8cbe23a4abf5dcf4f6cef15142`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; or ax, ax ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 09c0 678d0480` (10).

Z3: **sat**. Query: `24ba7d9837a75df6454d6a9c266daa88fc718250918b6b3fde17377b78fe1c9f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 210

ID: `ba3d579ca83e8f6029f1716ac353465df16ab182434593788995550463b03572`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 83c030 c1e008 b020` (12).

Z3: **sat**. Query: `9c96739762ee739a3fe014f9c9b7f8ca6b3e5d1b09de53c1894cb7fa78f4040e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 211

ID: `236ba81f2c0f1ddb0d89815dddd9563443f87085c6cf1de4d6334ff959780d3e`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; add ax, 0x30 ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 83c030 29d0 c1e008 b020` (12).

Z3: **sat**. Query: `86ce8974bd0b2fedfee4af46f882aeb93b3dd9ced620a0e5461a10f2433714d2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 212

ID: `bcccb407283a01dd5c89a21215cf6be8ff12f93185dd86f7f3d50b8d4388d9f9`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add eax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 6683c030 c1e008 b020` (13).

Z3: **sat**. Query: `1a8268362f75023f0db1c650da2153c7c06b87d706a801f4289f26ec7aec225b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 213

ID: `4bc73d030037b4f80980b47d7d93ea3a2e1d3fdd21682e99c195f5fd867e81ba`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; lea ax, [eax + 0x30] ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 678d4030 29d0 c1e008 b020` (13).

Z3: **sat**. Query: `d0ac78b58fd52e25191d36889c9fcac3d07dea5d6ff361253267a3e6a9e0083e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 214

ID: `28dc9dcf69f34bf13d302110b7529546527970bc7e08a4dbcc0533132e88917a`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `4ce8f274cc89d9118c87b9f31d2660cf885692b89c55bbe25a68bffdb15dce41`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 215

ID: `8851062a40a7051380a120c04d47dcb3ba9affedd19d3171f98ecb997cce0094`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `97f77e692003b006b5dfd001bc25078e6737c9c094deeb1eed511618517735dc`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 216

ID: `0b8087d840b541b497303e54dc5bff7ea9a9980ed3b27f8fec5ed63dc8e9ecee`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `200fc15b2e4152c0d6f2cd96f9d2b42b907867a4f9f1ae53aea98052062f24a8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 217

ID: `01ea43c7cae32d53657672cf2dd7a79c8187302703193a57ec5545aea0f3a08a`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `8bcaa7d923bc7d85031fb6f61025e3bd01ad663848fd319c8eb34f4b400ca742`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 218

ID: `eba1c32a4e8f45bc91bfdba189681b985f6e3fea7528c56569bcf6040c3073a1`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `88550352e30113f97b913feccba11f4762cb10f6c34274e6ce60311d4a7fc501`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 219

ID: `73c2b531d9958c93a0bbb4ee2f75135f0cb6091044069bb4d763cc124e534710`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `6c2495a6405751090646b4a039ed04d6f687a5a170ea52899ec73b96898943f1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 220

ID: `74555646dcea38b448b0013a57f4b1b70e81bba91653a782bcda19100be74a46`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `f02a62ea3fe6e63a99882dcbb229f82146c064b26a7eaa9dba8ff15c16f0a40c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 221

ID: `9f639606ee2bf8cdf8614919b6be60e34f4cc3791033ad3585e851649574ad27`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `279ff5831202946d51d90485eacd54f2bf2353104fde444c31e8bbba10df26ca`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 222

ID: `9e2cac2872dead1761324f8139c0c70a1dfa8143b9604baaa35c401bb2592a6e`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `c41b207e3303d262f8934d3c4c5459b466556946727c5e4c6e333384fcd9068b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 223

ID: `8fc927bf469e101d2c2d6653e759c5f70cb17c550f0a61c6dfada88945870774`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `dbf464c92f0cea4abd2cafc3907fbee19c8c9e99b4fda55bfa7a01080e21716a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 224

ID: `ee1a9f6588243bda63b521ec168d8b21b063c7db189b20048cb56a3893a7c8aa`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `8d2115a29a52c481f1788cc4daca517504e8212c3309419424d10f88504ec919`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 225

ID: `790b016144e7e6268958d6274f8ede1cc7eb28d0740f5964509a6df08be20995`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `c326cc7b8233228695af5a65d8108fed3a5c531ef95fb62f85725fdd7819db2f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 226

ID: `b101f12b34a0ead2968a0390ce2027c053a80d9bc3084c137fb18ce200e36a7d`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `0c39423e06241c815da0630f6c392c12dc03132b8738418c6e107e36c160b40e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 227

ID: `1fd2cf1d2b03d93205705c6d67b911aecee4233121d9528bfde2a2830355332f`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `3684fcaa3273114de1c632eff6c579c35f6fcf8745755c177d3456b49fd5847c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 228

ID: `e8c4486be1ff2de8c970d768a8b92b667d4dcf0d8d36a3f3b8581c0306f82d15`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `10981e4b9937628e22be4fae0f0ce8ba7cf4cdbe55bf35410218303aabacbf51`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 229

ID: `ba453be931c7f8dee7fdb17e78ce1b915eac511947311418fb620dee45f3dffc`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `f7a2bedf44033d2fc420015bc106611672cefbb5fda6285357eb6e469da25f9b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 230

ID: `a4f5ef6d1cc3bcf162a71860ca46835cba0cd629f8896f882dd2378df271a73d`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `b425dcafdbbcfd1551097d3dc4a4668334b9f692d107a9f873c8798730569bc1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 231

ID: `f2fb805044d6328324bb74c7734998c674f700c7a555be183a853ef396ea99cb`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `4ea58e1db4b46937ec7e447daa33b5856a3f3e6122c9e2329f6ab96730ef76aa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 232

ID: `ac941e1d2fee2bb3a80d142b8862e3bacdefbf8690660c22b5dbe3cd1dcff284`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `224e349e2c194de12a85855c0bbf0c41544ffe276e0f9f7740c41752f1f3823a`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 233

ID: `5a7442dc2d8d8732ceb581674682e6b67d0fd5e4ce3d25972c800ad9030d4093`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `42afbb75cd833edd27c04ace70cea35e668cf52367b617aebd89ff06d05b195f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.
