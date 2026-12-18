# Windows 9x superoptimization candidate catalogue

Each entry is a research candidate, not an integration approval. Full SSA, counterexamples, exact locations, live masks and CPU estimates are in candidates.json. Same-size or shorter code is not automatically faster. No Windows byte range is freed by this catalogue.

## Candidate 1

ID: `46de2b32d939ad79cf72f08c0cb4a6329f7cb20808dbd3f09ac1a7f23416fb4c`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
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

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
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

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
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

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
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

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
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

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `19a794a330733efb25a4dd60e172d2d622b674457be6ce4cd7dad73ed5af369e`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `f80ce0539add3ae4684ec5fc48c4008873bc08420e7a1a545de41e462dd5c85f`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `5b454288efed2237ce563d9efac3ed0ef42911259007639aa103d5653f1ee5ad`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `e428a2a7593879171e25150628a38efe9e84938ae5733e6ff98b19d79aa39014`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 11

ID: `e8f280d98ee6b95962f8fe58ebf22d6fdd24c463bb671893eb7301238ef5695b`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `29f1076bc601c191bb05f5031227bfc400da17dd46069700307af8089bd18afc`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 13

ID: `f50b438ccf6d7b6e5030bfd65986084c58058306a4b337e5f3ca3c23fc5a9b69`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903` (13).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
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

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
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

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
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

ID: `9bf99451aa2480defe976e5cc1bf387ff59763ef8edf5e7b53aca5ff497e0cc5`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; or ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 09c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 17

ID: `af622274ef37f15c92489cb5793f8403de60c3e6d6d4cd8df2f45de6455fea4b`. Module: 98fe/gdi32.dll. SHA256: `013fed812688960ffdbacd4741e56295b9c6586de07c107ad45f240ec629dd8b`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; and ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 21c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 18

ID: `e2c884e5bd63af118ee703391d168b46338c39ea357e6324fad200c3c81d0bd6`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 01f8 d1e0` (11).

Z3: **sat**. Query: `bd64f1860408a998cd24650ecbe22fb846dd2464063f4790226f064d70b13673`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 12.000 | pending | no |
| dx2 | 25.000 | 9.000 | pending | no |
| dx4 | 25.000 | 9.000 | pending | no |
| am5x86 | 25.000 | 9.000 | pending | no |
| am5x86_160 | 25.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 19

ID: `c4499e74322a7444bf6e4274cb8f81c122edc47cf35426b03c4bc43ea2b285eb`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 03c7 d1e0` (11).

Z3: **sat**. Query: `bd64f1860408a998cd24650ecbe22fb846dd2464063f4790226f064d70b13673`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 12.000 | pending | no |
| dx2 | 25.000 | 9.000 | pending | no |
| dx4 | 25.000 | 9.000 | pending | no |
| am5x86 | 25.000 | 9.000 | pending | no |
| am5x86_160 | 25.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 20

ID: `3d38821dd33c964e1696c280278beaef32a0dd1f5f61b0de6312b7cec9620164`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 01f8 d1e0` (12).

Z3: **sat**. Query: `2a3a1c5dc8801c6387a2d7dd0e2080f6609ec113dbc685d5c58c1ff23a67d7db`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 21

ID: `2e12a253340b965207076f13ecade39712ec7e701a38709b4c8c6a761dc1453e`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; lea eax, [edi + eax] ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 8d0407 d1e0` (13).

Z3: **sat**. Query: `2a3a1c5dc8801c6387a2d7dd0e2080f6609ec113dbc685d5c58c1ff23a67d7db`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 22

ID: `0e8204cbc7cd9d8e42f5cd7161ec80f40983f422ac37f1549c6f4d601c365b3c`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; sub eax, edi ; imul eax, eax, -2`
Bytes: `8bc3 29f8 6bc0fe` (7).

Z3: **sat**. Query: `af851821e31befa3b634e26285b6620568928bec4a5ad565a34a7f89abf675fa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 24.000 | pending | no |
| dx2 | 25.000 | 22.000 | pending | no |
| dx4 | 25.000 | 22.000 | pending | no |
| am5x86 | 25.000 | 22.000 | pending | no |
| am5x86_160 | 25.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 23

ID: `129a3fb2e182f12b00b73e5996d9f948a2a66fb84d110876ca6102a68d9578fd`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0x1a06c; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; add eax, eax`
Bytes: `8bc3 69c0ffffff7f 01f8 01c0` (12).

Z3: **sat**. Query: `9ad7aec5c464d49c0b05c7eda969ba4a42a3b2cb0f6e96099c438a458ebf1de1`.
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

ID: `8810657fadae4d9eca9b770db1e2deccb6b9dc531db436c11f12f52c89d9bd2d`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 c1e107 01d1 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `6c80d05b449f251faddfbf4d4e1a7ad7a4bd0d3273104627da72717c6668e8b2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 25

ID: `8fd84a0467caa325e5f22bb6f7324379d8e966310abeba82c77a162a083ac65c`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 26

ID: `a2a92526f1c24035e2ce5d7b8a3cae7b06b761845df37cc68cedee8bacfb7552`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0a 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 27

ID: `8001a3ede4339a44a2db89aeb92d5e1a0b1d5378a34bdb861222d45d4c0ec612`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4a00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `43eba9871a4bca24ea84c9fb72e4cb2b51a6fddaeb4a09eb81c90f10844c0db5`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bca 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `62b385cd30ed1ce8b321420b4ec010ff853e7af4a2f5310ba6b2696f11b0577d`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd855; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; add ecx, eax ; add ecx, 0x144`
Bytes: `89d1 c1e107 01d1 c1e102 01c1 81c144010000` (18).

Z3: **sat**. Query: `f5c4d8ae50c6337777ee8b029daa25ecda85e197bb18da29d996647fcd06d6db`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 14.000 | pending | no |
| dx2 | 22.000 | 10.000 | pending | no |
| dx4 | 22.000 | 10.000 | pending | no |
| am5x86 | 22.000 | 10.000 | pending | no |
| am5x86_160 | 22.000 | 10.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 30

ID: `49eef373f897d509dfcd8ecefc61e66bc03d62f6cf65b5ebd566de02bd00c256`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 c1e107 01f9 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `dd88fe42e432149ceedf767a9bd6fccf680771d7f749518f6ed4dcb7051260c0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 31

ID: `e7a9227e6637a49420db396226817b115719f2bbe862ee0a7b75de66c6f0d191`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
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

ID: `0527aac646752272d2b1fa74956838ca23d5931466a35abb3cb4f8c2a3397f9a`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0f 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 33

ID: `ea43fc306aae1591d1a37463977fa0b45ca1f5dbf562d4d385161950eeefa950`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4f00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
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

ID: `c6e84fea06ce0c0744f9969eccc09cdd486b16d5809e2a2a91f586ced5d3d045`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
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

ID: `1668421afd65ba67e9370905220df379df57f23fc95b370ab3461e3769a08f4d`. Module: 98se/msvcrt.dll. SHA256: `2d5670881a6d13a100e37da297f6eeb876f68b63073a28eb5d650625c60f9bf7`.
Location: .text / object None / 0xd032; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; add ecx, eax ; add ecx, 0x144`
Bytes: `89f9 c1e107 01f9 c1e102 01c1 81c144010000` (18).

Z3: **sat**. Query: `b9931f67c224bde2a0685e3138bf77eae3b981cfa2a8d834e7f417a8a3f5425d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 14.000 | pending | no |
| dx2 | 22.000 | 10.000 | pending | no |
| dx4 | 22.000 | 10.000 | pending | no |
| am5x86 | 22.000 | 10.000 | pending | no |
| am5x86_160 | 22.000 | 10.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 36

ID: `6bc5d899f8dadceb095dae2ce3d7fd4e7eb7862273f8c60d2ed49b4b2e966e29`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 01f8 d1e0` (11).

Z3: **sat**. Query: `5a7bd95443068cc7e5a1128c3cc60276cfc75bd3821d28b79af7856fbeec0fe4`.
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

ID: `8ecb62290a16a8c17e52f038318816be98ea1b23fb7fe29936f131dab2ac34e4`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; shl eax, 0x1f ; sub eax, ebx ; add eax, edi ; shl eax, 1`
Bytes: `89d8 c1e01f 29d8 03c7 d1e0` (11).

Z3: **sat**. Query: `5a7bd95443068cc7e5a1128c3cc60276cfc75bd3821d28b79af7856fbeec0fe4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 12.000 | pending | no |
| dx2 | 25.000 | 9.000 | pending | no |
| dx4 | 25.000 | 9.000 | pending | no |
| am5x86 | 25.000 | 9.000 | pending | no |
| am5x86_160 | 25.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 38

ID: `6a451084704b6bdc94c14476430e2ccec0d43e602089c110cc896fa87ac24469`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 01f8 d1e0` (12).

Z3: **sat**. Query: `c18a9493bd9d77a7c733166383a365d8fda59539199ee772929531e98e7b4054`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 39

ID: `2f265c82a436d002b4495df1e5f36da3407020a44dcc9613840a08e22f2d315d`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; lea eax, [edi + eax] ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 8d0407 d1e0` (13).

Z3: **sat**. Query: `c18a9493bd9d77a7c733166383a365d8fda59539199ee772929531e98e7b4054`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 27.000 | pending | no |
| dx2 | 25.000 | 25.000 | pending | no |
| dx4 | 25.000 | 25.000 | pending | no |
| am5x86 | 25.000 | 25.000 | pending | no |
| am5x86_160 | 25.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 40

ID: `8b4244ee69af5b0aca736bd22c3656fc9f211e6636e1bbae9939987bca58029a`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; sub eax, edi ; imul eax, eax, -2`
Bytes: `8bc3 29f8 6bc0fe` (7).

Z3: **sat**. Query: `0831fa35e25911c5206b171b5fb99f34775b9a3c2a76950000a06be80c68ef6c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 24.000 | pending | no |
| dx2 | 25.000 | 22.000 | pending | no |
| dx4 | 25.000 | 22.000 | pending | no |
| am5x86 | 25.000 | 22.000 | pending | no |
| am5x86_160 | 25.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 41

ID: `efe26a5fa2e2be82f42b2e94899eb8894dbc6aecea440dd595f325100de5e291`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0x1b2df; mode 32; stage small.

Original: `mov eax, ebx ; imul eax, eax, 0x7fffffff ; add eax, edi ; shl eax, 1`
Bytes: `8bc3 69c0ffffff7f 03c7 d1e0` (12).

Alternative: `mov eax, ebx ; imul eax, eax, -2 ; lea eax, [eax + edi*2]`
Bytes: `8bc3 6bc0fe 8d0478` (8).

Z3: **sat**. Query: `44288bc824bf97e79883309c4ba5a55472480827e718eb90521a4d59e50525d1`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 27.000 | 24.000 | pending | no |
| dx2 | 25.000 | 22.000 | pending | no |
| dx4 | 25.000 | 22.000 | pending | no |
| am5x86 | 25.000 | 22.000 | pending | no |
| am5x86_160 | 25.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 42

ID: `c1d7aaa66565f50a9ada90f340f78ed2954b83052f624159fb6692d0916c07e8`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 c1e107 01d1 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `44a71b73b9b12de57cb8645e1493d56d62594c2012b019a88a3cbad586ed39e6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 43

ID: `f1585cb952a602557dfd175f0d6f990723e17e542132cbaa1f9ab0049497931e`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89d1 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `f5bda75cdd7a9b0e5dbe94c770294e8973206ea59f383e421db1a784bbd0fa62`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0a 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `d77c3a0d14cf872cf316b3ef0568f0ae684bf39bf6a5f3ff53c3785409b597ae`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edx] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4a00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `351e5eabf0e7a89651dc92afb5233a2ad854b627667e403327c3936b9e7d1cf1`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bca 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `6b1307b2fd7d1776d4b0cf23ebd09d05e43faa801aeeb0007404992e19d91795`.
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

ID: `a454310c96101ebce2f5a7aa2c7e003fe622057cbac60348aeed41959621bf2d`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xda05; mode 32; stage small.

Original: `mov ecx, edx ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bca 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edx ; shl ecx, 7 ; add ecx, edx ; shl ecx, 2 ; add ecx, eax ; add ecx, 0x144`
Bytes: `89d1 c1e107 01d1 c1e102 01c1 81c144010000` (18).

Z3: **sat**. Query: `f5c4d8ae50c6337777ee8b029daa25ecda85e197bb18da29d996647fcd06d6db`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 14.000 | pending | no |
| dx2 | 22.000 | 10.000 | pending | no |
| dx4 | 22.000 | 10.000 | pending | no |
| am5x86 | 22.000 | 10.000 | pending | no |
| am5x86_160 | 22.000 | 10.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 48

ID: `51e2bf6792e4d08f264197ca3e6acd8176e6a7b41dc41f56f28f845821f2f9f4`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 c1e107 01f9 c1e102 8d8c0144010000` (17).

Z3: **sat**. Query: `afdf24fac08c82da8575312ab9d1adbe04bed92c92eeeac2dec0ac86f64c338f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 9.000 | pending | no |
| dx4 | 22.000 | 9.000 | pending | no |
| am5x86 | 22.000 | 9.000 | pending | no |
| am5x86_160 | 22.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 49

ID: `d5e6ab84eac4437bc91204827f92b99441a8ce36d93f1e666e14185c53dba37a`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `89f9 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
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

ID: `ccc69dae14d122f66ffff31bfdb49dd31ee21e53417f083bff24512d2b48a708`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d0f 69c904020000 8d8c0144010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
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

ID: `9b9558e552ad0ebc8a2ec992428ceff6e4d01302047c447ef2a5135b0387c1f6`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `lea ecx, [edi] ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8d4f00 69c904020000 8d8c0144010000` (16).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 52

ID: `916e660d3407383c2c3dd9d7602bb0278ee766fb3df31276a5a04095aaed93c9`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [eax + ecx + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0844010000` (15).

Z3: **sat**. Query: `c697fc968304bc9b3b6663bf0ef914041385d4251ab56ee34d7329030a8d130c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 53

ID: `c924eb37211550f8eeb7efe8e788792f9615a6fc83354bf7196adf8becb1b1f7`. Module: me/msvcrt.dll. SHA256: `55553cd90ed08e8dd0aeaf27f5ae92b28741b0e7ed987a93573f17267b7a336f`.
Location: .text / object None / 0xd1e2; mode 32; stage small.

Original: `mov ecx, edi ; imul ecx, ecx, 0x204 ; lea ecx, [ecx + eax + 0x144]`
Bytes: `8bcf 69c904020000 8d8c0144010000` (15).

Alternative: `mov ecx, edi ; shl ecx, 7 ; add ecx, edi ; shl ecx, 2 ; add ecx, eax ; add ecx, 0x144`
Bytes: `89f9 c1e107 01f9 c1e102 01c1 81c144010000` (18).

Z3: **sat**. Query: `b9931f67c224bde2a0685e3138bf77eae3b981cfa2a8d834e7f417a8a3f5425d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 14.000 | pending | no |
| dx2 | 22.000 | 10.000 | pending | no |
| dx4 | 22.000 | 10.000 | pending | no |
| am5x86 | 22.000 | 10.000 | pending | no |
| am5x86_160 | 22.000 | 10.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 54

ID: `1add613416e76f7a40c21acbc24b640518cda3640dd44467090a47b8cf70b563`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 8ad0 6bc005` (10).

Z3: **sat**. Query: `ab5ad8fee38892336a33b694f472df7be5059d442a6243ef276e45dade2a7b7b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 55

ID: `a74053c17ca53689150ff24ff2e8d795f913942b30e2222980f347ebb4202988`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 88c2 6bc005` (10).

Z3: **sat**. Query: `ab5ad8fee38892336a33b694f472df7be5059d442a6243ef276e45dade2a7b7b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 56

ID: `0aa4ad50b7b7504db91d8fdd7477da8f3483f3ce04ef49c4176fb2da211d8096`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 09c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `ab5ad8fee38892336a33b694f472df7be5059d442a6243ef276e45dade2a7b7b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 57

ID: `e5c39842219c0f1813a9e86a0dac0188069e1e6bf1f1a5f0dea4038a1d031f6f`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 21c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `ab5ad8fee38892336a33b694f472df7be5059d442a6243ef276e45dade2a7b7b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 58

ID: `a93e0b11ddda12de31b000160bdc5a31c5618ee2217b13c466a83c68ebd7a96a`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 8ad0 6bc005` (7).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 59

ID: `76cde7f31a3590c673e851f788752be4d6ebf088524d678275f89d19bfbc1d22`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 88c2 6bc005` (7).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 60

ID: `9e1faf1e835ca83a272c04febc73e4941ab23b8d3d5ebce00a7beaa41ebc9432`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 09c0 8ad0 6bc005` (9).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 61

ID: `ae72acf80ebe5214cf4fe2ce16b0ac5fa3c39081a4fb38761562ae034eb668e0`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 21c0 8ad0 6bc005` (9).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 62

ID: `85b10bfea90f2613fd5eeca83b0fc46c189171cddeae0015407eacfd85f8f084`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d0480` (8).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 63

ID: `ea884e7ed85612a6e3bcc576fcc5615086e4a16191f8db2ad342d1af4e4db4b7`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d448000` (9).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 64

ID: `8be4e2622b94fdd946b8cfe13d03bcea9f96ff78d6a619bdc2d357da53eb9625`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d848000000000` (12).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 65

ID: `4028e4de0a83f03663da96c5940c8542f5d5528d761a9f67efeb4e5c011a9d82`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; or ax, ax ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 09c0 678d0480` (10).

Z3: **sat**. Query: `319aae625d3149def9996e154070f4aa2b8aecc36abd577fecc00e108a58cfb4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 66

ID: `2d5df6ed7d3de1c0a533444a52384815ea8732eae5f0e6e486dbaed033e1ad41`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 83c030 c1e008 b020` (12).

Z3: **sat**. Query: `5ed55cfa7cd1d5e386696527f3bbf9b043f53716a8a4029b095d9e16ebef3d89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 67

ID: `b014a4c9eae7e459c88df915a27807a054ed2072d181b5d8ef7d6b09491b21ad`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; add ax, 0x30 ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 83c030 29d0 c1e008 b020` (12).

Z3: **sat**. Query: `5ed55cfa7cd1d5e386696527f3bbf9b043f53716a8a4029b095d9e16ebef3d89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 68

ID: `c13dcb8044323cd64d0d7e30f0e754d37603da9e286b31b0573c39c9c6fb29d3`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add eax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 6683c030 c1e008 b020` (13).

Z3: **sat**. Query: `ca56cb7ffc839b9410210595e215739d76dfb847658bc236075d35d1b6a36491`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 69

ID: `0e59cba237e8e9fc11107395124bf413e133a0bfb874b0c5800df77fc554b5d5`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; lea ax, [eax + 0x30] ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 678d4030 29d0 c1e008 b020` (13).

Z3: **sat**. Query: `5ed55cfa7cd1d5e386696527f3bbf9b043f53716a8a4029b095d9e16ebef3d89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 70

ID: `fa32144c70bac131f556fdf8fa655ab46881195e9df3d798bba0b3880f71ce46`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; or ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 09c0 c1e008 b020` (14).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 71

ID: `efe0cec29ab3fbe3a7cf6b1fdaed56bf5627e53f1ffd18c14dae4920d990f589`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; and ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 21c0 c1e008 b020` (14).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 72

ID: `03df5c8d718e1c1665901392a230e6121691a312164b24f3363d471bd4209e35`. Module: me/vga.drv. SHA256: `77a500d1e7b48f38402c414d4c6c2568a00c5eaa96886fd1ba9f0b17c8487a4b`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; add ax, 0 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 83c000 c1e008 b020` (15).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 73

ID: `7d742d689cc9bdab022ae0f11d1b8bab8b0918ee400f20169945f773268fdc04`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 74

ID: `1702cf81e45f6d1af770818d7905bdf6f2bc3e3a474eec4e81330e47ffabe6d4`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 21c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 75

ID: `6c78c2b1070c947a18c6d9375ccf248eb017c2ee587e27383cd42724e1cf3120`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; add ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c100 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 76

ID: `e325736efa596d317e66d50f193b8db460067455ccb997158d40f68ac311aabf`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c900 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 77

ID: `ce4216dbfb25e1919c18027c88944d17847415e9b5ec03a4676f16ab43422f05`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3414; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 2 ; sar ecx, 1 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f902 d1f9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 50.000 | pending | no |
| dx2 | 45.000 | 48.000 | pending | no |
| dx4 | 45.000 | 48.000 | pending | no |
| am5x86 | 45.000 | 48.000 | pending | no |
| am5x86_160 | 45.000 | 48.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 78

ID: `af06a93bfaa1e1dbedbe5c2b117fbb05844ad23baa613ede7d8ad9d46e78f992`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d491f c1f903 80e1fc` (15).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 79

ID: `ab6b09107fd71f3bf460223806632299d3675caadea01e5c5366a8ed07485d66`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 80

ID: `c34ceeb5f0857a357c1abb307b6f7dcf03ef1c0290d2a44dc7a256f9f4fe00ce`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 81

ID: `3d3b7eb9af7dd0ed6a9b4afa142f54a3fbf8c308a044ffeb4211e891741fdb0c`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 82

ID: `51aa6cc99364c6432f73fbf8930e9da76a738823150580038f8b13fd037acef5`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 83

ID: `a196196ade9e2e25725d34ec7d2b7d053f8c67a4de42d200788baa83bf477ea7`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 84

ID: `0e9b49dd665612d5be5d1b26b224f1aad85ce5819dd67339d13a69e3e2421587`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 85

ID: `1b2d158991570e29ad29fb75406ef4a50f77a34c4effd092067906d6967f9ba0`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903` (13).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 86

ID: `564b7a29efd3e6b3fb35a21664ae04080c0e688151b1062e8a0ed9dcc6f774bb`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903` (15).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 87

ID: `fad5a77139d27bc61863798b9d00148ed76c16095c9d36fd6f590642ad6d5c4a`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903` (16).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 88

ID: `7c1b2b160f2f4d807152d2c6a6f0fb3e646b101345aa73a795a4af9aab3fdd8c`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 89

ID: `735b74031b0b82e9b826cabebc440bb9819d23d5b0ecdbae551390e905684a3f`. Module: 98se/gdi32.dll. SHA256: `8d19211138ad53f473bd276832af1d75289f074a2428f5f814c2ae53fe0bbe21`.
Location: .text / object None / 0x3411; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 90

ID: `847a84dca208b0379b5e1d37af097c624e11dd2d48098e42968503808eac760d`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 09c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 91

ID: `ab1ff0a0d80d9fd51b009fc7b491be4cef2ee528e48cc1ecdbc213e9095d2025`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and ecx, ecx ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 21c9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 92

ID: `e75b2cc9b9fd626768bb5c556eefad943954b6d89d7f84da8fc48c779fb4e9e1`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; add ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c100 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 93

ID: `114d229c80f0aa96c832cc2a5da0886a6393ed75a050be263feb0f923fff66db`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; or ecx, 0 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 83c900 80e1fc 0fafcb` (18).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 49.000 | pending | no |
| dx2 | 45.000 | 46.000 | pending | no |
| dx4 | 45.000 | 46.000 | pending | no |
| am5x86 | 45.000 | 46.000 | pending | no |
| am5x86_160 | 45.000 | 46.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 94

ID: `69ee32e5baeb5e71a2fb883d95de10bc31f6008f27ea7fbe133ac2673cc0c8fe`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3444; mode 32; stage small.

Original: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f903 80e1fc 0fafcb` (15).

Alternative: `imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 2 ; sar ecx, 1 ; and cl, 0xfc ; imul ecx, ebx`
Bytes: `0fafcd 83c11f c1f902 d1f9 80e1fc 0fafcb` (17).

Z3: **unsat**. Query: `18921a9dbcee734448cb54b7c0c0956e3e03b4f2805fe10c582db45ce54770bb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 47.000 | 50.000 | pending | no |
| dx2 | 45.000 | 48.000 | pending | no |
| dx4 | 45.000 | 48.000 | pending | no |
| am5x86 | 45.000 | 48.000 | pending | no |
| am5x86_160 | 45.000 | 48.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 95

ID: `44fb5123a97c2ace6566416649973d5c231e83945266073ed46e22dc2be0076d`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d491f c1f903 80e1fc` (15).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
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

ID: `eeb46bd575f84fd754bd578290bfaa35022f3b50f60fd8af144fb953e293a285`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d4c211f c1f903 80e1fc` (16).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 97

ID: `a5d05e947260e503037c2a53d2bd0a285eab6b3e09ed5aaa9ad1c612ecc7ef39`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903 80e1fc` (18).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 98

ID: `bddc4823fc1bae4378a17b7847aad66c2b25e00c2482f8606808b47a084cb720`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903 80e1fc` (19).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 30.000 | pending | no |
| dx2 | 28.000 | 28.000 | pending | no |
| dx4 | 28.000 | 28.000 | pending | no |
| am5x86 | 28.000 | 28.000 | pending | no |
| am5x86_160 | 28.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 99

ID: `07cfaea73bebb097f894925ce29a835bc8c235a9e2629081ad570ba23a346b8a`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 100

ID: `9a96e18a62b597818b56c0762bc867fa6cf039c97c5c372668a6f825cdb9cfe2`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f c1f903 80e1fc` (15).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3 ; and cl, 0xfc`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903 80e1fc` (17).

Z3: **unsat**. Query: `86e97c721feb0c8278cd3f624e81ef6e1575b0bae9e0323462dc90d4e72d6a46`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 30.000 | 32.000 | pending | no |
| dx2 | 28.000 | 29.000 | pending | no |
| dx4 | 28.000 | 29.000 | pending | no |
| am5x86 | 28.000 | 29.000 | pending | no |
| am5x86_160 | 28.000 | 29.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 101

ID: `9db59faba16c365b1b3357b99215babe262ed3edde3c0caf8ac37c04d1cbb5e6`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d491f c1f903` (12).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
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

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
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

ID: `6f1d9eead656ada3a7be6943b64f4fb54d40845c55a419fb2c3a7cacd1872ac7`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d891f000000 c1f903` (15).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 104

ID: `092f78d998ece3b7f3c1ad336a0614236ab0ec8bdf7f460c95ff3c593863a24f`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; lea ecx, [ecx + 0x1f] ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 8d8c211f000000 c1f903` (16).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 27.000 | 27.000 | pending | no |
| dx4 | 27.000 | 27.000 | pending | no |
| am5x86 | 27.000 | 27.000 | pending | no |
| am5x86_160 | 27.000 | 27.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 105

ID: `53f03ba63ce67da8f6bfef110f307e57bb16721c8f4d3f69d087c7c22f0803fc`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; or ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 09c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 106

ID: `644f6d4d42d61d6f6c6e8e23779f47e0234567db56605f82f48cdbe7f809a113`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; and ecx, ecx ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 21c9 83c11f c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 107

ID: `1da79ae42592d7279b9091a3ab6a5385c89937e064e32e665ee840b12b501275`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; or ecx, ecx ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f 09c9 c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 108

ID: `95c2bbb33697c276126cd28cae523565398f8c1d497f2c140c3b25a2622c1984`. Module: me/gdi32.dll. SHA256: `9849996cafb98e048dbfe77c71fb74be7473a58082b99b6ea5e6888e26c11f69`.
Location: .text / object None / 0x3441; mode 32; stage small.

Original: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f c1f903` (12).

Alternative: `movzx ecx, cx ; imul ecx, ebp ; add ecx, 0x1f ; and ecx, ecx ; sar ecx, 3`
Bytes: `0fb7c9 0fafcd 83c11f 21c9 c1f903` (14).

Z3: **unsat**. Query: `0cb9e66ccd9e0e5b42b26c787c61ef3ac4bedef954b2401c0738a7e86e436842`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 30.000 | pending | no |
| dx2 | 27.000 | 28.000 | pending | no |
| dx4 | 27.000 | 28.000 | pending | no |
| am5x86 | 27.000 | 28.000 | pending | no |
| am5x86_160 | 27.000 | 28.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 109

ID: `611a3b049f9f7223989353a7ed940597e2e5de15fe45f245458f65531659e6c0`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; add ax, ax ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 01c0 678d0440 03f0` (10).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 110

ID: `e3daaabce0a7d7f977081220fc2397b827c57a02705150162a4e70fc1b3e24c7`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; shl ax, 1 ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 d1e0 678d0440 03f0` (10).

Z3: **unsat**. Query: `d5deca6878aa90d741d196a0590a9a31e245d1d86b4307fec3d27a946ea97c7d`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 11.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 111

ID: `0169249d69e7e2dab26a5364ad7cdc39754f789f4bd2c2570e16e5545863bca4`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax] ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 678d0400 678d0440 03f0` (12).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 112

ID: `4d9760eab268f1b3d05067768e1ada8352c0f3def8c4f7291352f304796df14e`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax*2] ; lea ax, [eax + eax] ; add si, ax`
Bytes: `f7d8 678d0440 678d0400 03f0` (12).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 113

ID: `2c3d2a8064750d5a6e6ed8ee67e4cde5747364c9dd60217544ff8af56356eeab`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 01c6` (7).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 114

ID: `778002a0f8f123cb38b43e56296cf234434939803ee6f867f19661a2c5922421`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `dec ax ; not ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `48 f7d0 6bc006 03f0` (8).

Z3: **unsat**. Query: `26adbbdcdeefc6aac54a877fb7ee0ec208603ef98992f68edbfe6df3ac7f8faa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 115

ID: `b3dc9a97aa03fd4914d859b4f2bd725dc26d53e24d02c4535e8e27509929a003`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `not ax ; inc ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d0 40 6bc006 03f0` (8).

Z3: **unsat**. Query: `44bc50d430b985716730d2dbc21c3076c405a227c45a7f13df7cbe7a802ae48b`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 116

ID: `a3051c489e9c55891674bafdadc1af61ede3a8c9e6866ed139b27fd838160299`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `imul ax, ax, -1 ; imul ax, ax, 6 ; add si, ax`
Bytes: `6bc0ff 6bc006 03f0` (8).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 42.000 | pending | no |
| dx2 | 22.000 | 41.000 | pending | no |
| dx4 | 22.000 | 41.000 | pending | no |
| am5x86 | 22.000 | 41.000 | pending | no |
| am5x86_160 | 22.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 117

ID: `aef9a920ec6f93b25a2c31081f542acdd1cf5454be227a77822bcba1e3252df8`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; or ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 09c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 118

ID: `3eed748af4227d2edb47f01b7dd07a1aa45941ca53ae98f17a0000e07814dd1e`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; and ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 21c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `70d97a59fba24e08e1299d42e5165676909342d6c434b9dde41b53542d366bf5`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 119

ID: `92d7340ed3c3d15d5c30b7eec6476535988b6f40e9f1f505dc6389f97a1835f4`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax ; cmp esi, 0xc0000000`
Bytes: `66be000000e0 6621c6 6681fe000000c0` (16).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | 2.011 model cycles saved in USE16 harness | no |
| dx2 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| dx4 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| am5x86 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| am5x86_160 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 120

ID: `45f3ee74552ab11d452b68865d7341947751cd5bb4bf714ce9bc3a53ebb3dbc6`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `6689c6 6681e6000000e0 6681fe000000c0` (17).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 121

ID: `b9992ab24ae200fdb87a48fe5a8b28f5d1dfbfccaf31faebb5a41f198c64a8d5`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `lea esi, [eax] ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `66678d30 6681e6000000e0 6681fe000000c0` (18).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 14.000 | pending | no |
| dx2 | 9.000 | 11.000 | pending | no |
| dx4 | 9.000 | 11.000 | pending | no |
| am5x86 | 9.000 | 11.000 | pending | no |
| am5x86_160 | 9.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 122

ID: `3746751d1c61c1eede1e5c923f9a920f7b8431acb4c8c166b729ee75db52ad44`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `lea esi, [eax] ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `66678d3420 6681e6000000e0 6681fe000000c0` (19).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 14.000 | pending | no |
| dx2 | 9.000 | 11.000 | pending | no |
| dx4 | 9.000 | 11.000 | pending | no |
| am5x86 | 9.000 | 11.000 | pending | no |
| am5x86_160 | 9.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 123

ID: `ded231675fa5ee92254f2744fe822ac737ab06b1a136416786a5283656ac2b7d`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax`
Bytes: `66be000000e0 6621c6` (9).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 124

ID: `99796cca297f1af4f67e37fdb84cab5863163dbdc6e2be8df1a71661f7218dce`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `6689c6 6681e6000000e0` (10).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 125

ID: `9b2c9e95124c197283e7885711e2391596acc4d3f86a8e486c5d38241ceb96ae`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `668bf0 6681e6000000e0` (10).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 126

ID: `0ca6387700b32894220234a59c46c0d21dec66ea69bc0938ba8813f2c5775c6b`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax ; or esi, esi`
Bytes: `66be000000e0 6621c6 6609f6` (12).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 127

ID: `9e00470faf0180ae00d94e96b599c25f56c7ef911b3c09b835868cd17d389c2f`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; mov esi, 0xe0000000 ; and esi, eax`
Bytes: `668bf0 66be000000e0 6621c6` (12).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 128

ID: `44f9acf906ba5a1aec5a4c9bc9706d5ef552d2e52954b5ef5595cf01feefa6e1`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d400f 6683e0f0 66c1e803` (13).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 129

ID: `1a244de744f1e1de7015a6a8f96dce84a5a1d431608672958ef180170ef3595a`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d44200f 6683e0f0 66c1e803` (14).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 130

ID: `9a12e8f09d4e2a68bfc1fe4ccb1bc2a987db34189659e9b6bc2ae52ea94e6fab`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d800f000000 6683e0f0 66c1e803` (16).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 131

ID: `35fc08b941867276f718035ceb10e388db73b89dff667df48fc7aaccf78669da`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d04050f000000 6683e0f0 66c1e803` (17).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 132

ID: `b171bbdeed0d7c19fe6b60c79c22c0eb4150dbb6837fa5c0fd052b043c8962a8`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; add eax, eax`
Bytes: `6683c00f 66c1e804 6601c0` (11).

Z3: **sat**. Query: `ad6a24509645a6d30b12341f251c69521962e595f3a1dc4028df8bcbe975ce24`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 133

ID: `0e4fe10de6acba5585172ce84f0b7bdbec4b99f260006e87f3db7917b0088afc`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; and eax, 0xfffffff0 ; ror eax, 3`
Bytes: `6683c00f 6683e0f0 66c1c803` (12).

Z3: **sat**. Query: `d09689f08d4fe0434e656640447f18447c070cf5b4b3c99b000b563758185ee9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 134

ID: `f57444eab29099409331db98d27093ed4231a42c3cdb17670a6c44c20a6b5b46`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; rol eax, 1`
Bytes: `6683c00f 66c1e804 66d1c0` (11).

Z3: **sat**. Query: `239a437e3ab278a3471bb7c4236e820d8fcdb46e22c90f41f053a36d9ffecb25`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 135

ID: `257ccea47678bec0ba2d8c092a07a2f1f10ca8e29fb95627da80c7172829aed1`. Module: me/dibeng.dll. SHA256: `ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; shl eax, 1`
Bytes: `6683c00f 66c1e804 66d1e0` (11).

Z3: **sat**. Query: `cc3311169f8579cfb5f0413c6da90041d3d861e8e1db74ed52372127b7ea3304`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 136

ID: `48ee37b3913e943c3be39ba8422799f6012dac883533edd350e36c221cd8d199`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `dde7e816d2dea75ce60be246f1ab600f40601c3e5a16e023e0d6d598e7b4aa16`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 137

ID: `705b503acfd74dd6f89728a63a1e6fbe2d91d0550ed7fbd5ec8b18c4d9cd5f99`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `d6fbc29245e0b25112dcc8761e95652ab2c5a5655d442c87f5ce6dac1212f681`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 138

ID: `142849ddf0b162f8e6ce503cb03c663ccf13d32ffac8363d10a3ee0fc589ce3a`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `f4d40de7142182f85e5c830152096911e2a5bc8eb6fd9fd13fa027005ae3f60e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 139

ID: `1d61e136b4aa2c56725d6556ab2c69e6d8b7be7151414f0c044e344b79d17b44`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `f4d40de7142182f85e5c830152096911e2a5bc8eb6fd9fd13fa027005ae3f60e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 140

ID: `cd6d7a580e1e9758703e518fdd0df4238bca5c57b857ab7be52df98aad211049`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `dde7e816d2dea75ce60be246f1ab600f40601c3e5a16e023e0d6d598e7b4aa16`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 141

ID: `154329103b847cc6ad77d6bae1f33dbfef80f17baa2bc2177bc7ad30d008a0da`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `0bbe64256b6dc131a641a62f031ba8025940b85ae16f338a2c2cb7079d3f5c01`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 142

ID: `1c6a154cc3b2ff8d796f32fca51a0faebab45b8e11034ecdaa6b90d770c1bc24`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 143

ID: `e6a17316895f59660d14ca9973d9a3ef2de202519ca5de7d0e092c7ffff3a767`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `dddc39840274c41f929c1a981b8913b7d4b46b8f074a7e29d7decb28f09dc540`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 144

ID: `85e86b517ea0767282b51972c225c69b4a154ac2b426ef35122252779388f4d1`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `919aa665043acea8004349d56460b6bc92ef3c5400566ea21caec3decc930aef`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 145

ID: `944a4ebda51f295d7f5e9b11ad0ba8e6a9dece40c3fc942c4cb8916e81a1a61f`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `919aa665043acea8004349d56460b6bc92ef3c5400566ea21caec3decc930aef`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 146

ID: `f6d8fe5fba8ae99a8de09e7a4053f0423932f1206428c9d91b4e4177c1342955`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 147

ID: `48275961accbd2b8d84023acddb5579aa5421e3c307b6c0eb2b759cf0a6a7767`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 148

ID: `1e5af3fde7ff4d450e2061539b9796074d05fb2d582b07f082926b02237b91c4`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `e64be5d39e168786365a659eb67464149c82720b5c7fead7b3934ed574681747`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 149

ID: `c2563e5edc54a6be452b9bf49478eb34d4de70363547fc70dd20630f0dd66071`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 150

ID: `2f01e260af2fa457079e17284a56c3075c27f102e3988ed8ac4137726f5d561b`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d4cff00 01f9 03c1 2d3000` (12).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 151

ID: `c883bbded15b21d07da295a879932fe55eb67b6adc31e9693c02d5cff19b3d03`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d8cff00000000 01f9 03c1 2d3000` (15).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 152

ID: `bdd42a3a19bcbbbc78b42889eb852835d160b61bb7ceb33572e25167546d6823`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi] ; lea cx, [ecx + ecx*4] ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0c3f 678d0c89 03c1 2d3000` (13).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 153

ID: `ba5473ea8242565a1430bbcefaa1305e42c775bcca0d56f67493a92b5ec73f96`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 154

ID: `a973e3a598b83e7c951c7d38a8816dbc8dcc8e695ec14062cef5afc241e4b9a8`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `39555a040a36dffca1351ef710e6489a2758d7af08ff5faa2650470640036ceb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 155

ID: `6fad8ce23b74b88f418762bb343c1d9f950f99cf2210197b70ad003548668ee9`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `f3704807056fde16e0595a59cd12e2ad2fa789feba490566192f2311a59228b9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 156

ID: `7e62e64e86aa3aa99ac5d6d543cecd65859ae21da13006c9c9e23c3895f96291`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `f3704807056fde16e0595a59cd12e2ad2fa789feba490566192f2311a59228b9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 157

ID: `cd8b49b63b974f6eb3adace0aaa98630dea7475a15010d0be39a24481460008e`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 158

ID: `dc3da231410ab53a4395bd7eff2e5e68e2e3b36efda1e5fe42d38f88e98eaf6a`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 159

ID: `4862d519f71d57f54194c49a48fc5ef5e1291514146aae94434eafa916b1fe70`. Module: me/gdi.exe. SHA256: `b07f0b9981dbd511497bb8f42ed9bfa67621d875d9b9de701d8e476c1d0a2779`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30`
Bytes: `6bcf0a 03c1 83c0d0` (8).

Z3: **sat**. Query: `54680d98674eedcc7bf06e61a94ad09248b2a7fb82d677117a2ea73dfc9965bd`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 160

ID: `be90095be8987f76a494bacfa527f6239f4afebc342b50de14d2abf0e3e3a18f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; add ax, ax ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 01c0 678d0440 03f0` (10).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 161

ID: `15338ed24b64b3faea39ee280bcde9faccce86c6347455f5fdb10853fe70a95c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; shl ax, 1 ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 d1e0 678d0440 03f0` (10).

Z3: **unsat**. Query: `28220a0eff637a4f32a0559d616367860277e88cc42abbaa2f447a84c8aaddb7`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 11.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 162

ID: `3b4bf5971c0a5a6ae6b05271f547ccae3bc7a9f8a4620ec5e3fb4c41f8abd4d5`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax] ; lea ax, [eax + eax*2] ; add si, ax`
Bytes: `f7d8 678d0400 678d0440 03f0` (12).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 163

ID: `1f0be9fa1c218d4fd05a46930aeb0489f111a2f7870d01dcbec606deb91613d2`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; lea ax, [eax + eax*2] ; lea ax, [eax + eax] ; add si, ax`
Bytes: `f7d8 678d0440 678d0400 03f0` (12).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 164

ID: `13f847abb8829c1fc336820dba98637d8b03c1f60be67545db9d01d1e5a388e8`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 01c6` (7).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 165

ID: `03944c7f2540c0e11b19222454fe6dffa52291c7f202b8510398cfeaef70ea6b`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `dec ax ; not ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `48 f7d0 6bc006 03f0` (8).

Z3: **unsat**. Query: `26adbbdcdeefc6aac54a877fb7ee0ec208603ef98992f68edbfe6df3ac7f8faa`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 166

ID: `dec72137d611e5c45abc960877677bd86036dd314c68e99fc79b09c31c23ed0c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `not ax ; inc ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d0 40 6bc006 03f0` (8).

Z3: **unknown**. Query: `a3ebdd4186a08901c2bd0793cfde9a44f3707812acb741b783f3c80dfaca7e73`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 167

ID: `101b53f8a221d904b44d1fdf32b2a33729ebd33ec84856f6555010d2f9f1d560`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `imul ax, ax, -1 ; imul ax, ax, 6 ; add si, ax`
Bytes: `6bc0ff 6bc006 03f0` (8).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 42.000 | pending | no |
| dx2 | 22.000 | 41.000 | pending | no |
| dx4 | 22.000 | 41.000 | pending | no |
| am5x86 | 22.000 | 41.000 | pending | no |
| am5x86_160 | 22.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 168

ID: `67a0a2017cc3e639b0e418d11d1abfa6aae58cf9180a6fe707f31f3f9e13a9d6`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; or ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 09c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 169

ID: `0d26c5c4550182954503a51b1e3499f8dced6190b6247fa39351e83c127fd061`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment1 / object 1 / 0x9c3; mode 16; stage small.

Original: `neg ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 6bc006 03f0` (7).

Alternative: `neg ax ; and ax, ax ; imul ax, ax, 6 ; add si, ax`
Bytes: `f7d8 21c0 6bc006 03f0` (9).

Z3: **unsat**. Query: `034e9e8ddc290192ae3a6f18c78dd668f6e892fa1732e3b7761de6d142390bbb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 170

ID: `7a2579af6b0dcf9c08d4c4b3bb97faeb4d60efe9609818e6bf7faa0b420f1e40`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax ; cmp esi, 0xc0000000`
Bytes: `66be000000e0 6621c6 6681fe000000c0` (16).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | 2.011 model cycles saved in USE16 harness | no |
| dx2 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| dx4 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| am5x86 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |
| am5x86_160 | 9.000 | 9.000 | 0.000 model cycles saved in USE16 harness | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 171

ID: `b44eb3636e7139ce5145ae88d7a8d09691f9ceaf66537807fc98e25a025f2049`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `6689c6 6681e6000000e0 6681fe000000c0` (17).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 172

ID: `54e76b8447c373d81b056c87db6768787a69e2bcfeef40fcbf652b87dd8b9370`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `lea esi, [eax] ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `66678d30 6681e6000000e0 6681fe000000c0` (18).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 14.000 | pending | no |
| dx2 | 9.000 | 11.000 | pending | no |
| dx4 | 9.000 | 11.000 | pending | no |
| am5x86 | 9.000 | 11.000 | pending | no |
| am5x86_160 | 9.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 173

ID: `212201a398e215ac54b899ea565b81dc671546b04d512534109e93da722a0197`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `lea esi, [eax] ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `66678d3420 6681e6000000e0 6681fe000000c0` (19).

Z3: **unsat**. Query: `e5de109a23722c73a99c71ffa612cc762520fade7ec70893648b4125317809fb`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 14.000 | pending | no |
| dx2 | 9.000 | 11.000 | pending | no |
| dx4 | 9.000 | 11.000 | pending | no |
| am5x86 | 9.000 | 11.000 | pending | no |
| am5x86_160 | 9.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 174

ID: `3b3cc4b9288e9cef8c5ef9875fff77485bf982c09bf2a5eba8eda049f23cb55c`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, 0xe0000000 ; and esi, eax`
Bytes: `66be000000e0 6621c6` (9).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 175

ID: `fa65ad51d66a9c1cb8d144d80933fb22d44e49bb69927edf4396077b0004bb6f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `6689c6 6681e6000000e0` (10).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 176

ID: `f06bc478419fa34492899b22e8b2ac527cc4b88a46bfe368b7475813d94aafcd`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000`
Bytes: `668bf0 6681e6000000e0` (10).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 8.000 | pending | no |
| dx2 | 9.000 | 6.000 | pending | no |
| dx4 | 9.000 | 6.000 | pending | no |
| am5x86 | 9.000 | 6.000 | pending | no |
| am5x86_160 | 9.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 177

ID: `35583aee6dc3705a471d38b371ab226c79997ae9ccffb5dcdda83b202e3a48fa`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; mov esi, 0xe0000000 ; and esi, eax`
Bytes: `668bf0 66be000000e0 6621c6` (12).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 178

ID: `7011f975b8897fd40adda49178a65d1e40b61c5b7fdc617bd41e9d7d6ec4f46e`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x2194; mode 16; stage small.

Original: `mov esi, eax ; and esi, 0xe0000000 ; cmp esi, 0xc0000000`
Bytes: `668bf0 6681e6000000e0 6681fe000000c0` (17).

Alternative: `mov esi, eax ; and esi, 0xe0000000 ; or esi, esi`
Bytes: `668bf0 6681e6000000e0 6609f6` (13).

Z3: **sat**. Query: `4ef6b98b367252faa9b15a1e2b84b2842ebdb43ef4d497728ecf5794ecf3fb99`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 12.000 | 12.000 | pending | no |
| dx2 | 9.000 | 9.000 | pending | no |
| dx4 | 9.000 | 9.000 | pending | no |
| am5x86 | 9.000 | 9.000 | pending | no |
| am5x86_160 | 9.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 179

ID: `cc74f79809389a27831052f04ade71efeeadb283c1b0f652fc0216f0c3f16661`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d400f 6683e0f0 66c1e803` (13).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 180

ID: `c9d6fecd71ad756532fcb388d42b80b2857b36d43508bb78f7d81b8bf4408f6b`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d44200f 6683e0f0 66c1e803` (14).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 181

ID: `06e02c0759bc348d5e393fdcce2e41824cc42b004521d3f13ba116ea73cc55dc`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d800f000000 6683e0f0 66c1e803` (16).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 182

ID: `137c26bdac76ec34822d954ca5e8af82615af0a4a36042e2726ae8485e4eb649`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `lea eax, [eax + 0xf] ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `66678d04050f000000 6683e0f0 66c1e803` (17).

Z3: **sat**. Query: `f14a289867a55c35ca4aa2862c45687ea67fbb5a9f357c681eb08fbf346b4848`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 15.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 183

ID: `95f3cf7aabbf6061fac3a86963daad8222244d958bd294478607200d733c89b3`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; add eax, eax`
Bytes: `6683c00f 66c1e804 6601c0` (11).

Z3: **sat**. Query: `ad6a24509645a6d30b12341f251c69521962e595f3a1dc4028df8bcbe975ce24`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 184

ID: `31c561ecaed4e7ec694e5c3af0096c75b8942ce9f20fce1eeec5c4dd1593603f`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; and eax, 0xfffffff0 ; ror eax, 3`
Bytes: `6683c00f 6683e0f0 66c1c803` (12).

Z3: **sat**. Query: `d09689f08d4fe0434e656640447f18447c070cf5b4b3c99b000b563758185ee9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 13.000 | pending | no |
| dx2 | 11.000 | 11.000 | pending | no |
| dx4 | 11.000 | 11.000 | pending | no |
| am5x86 | 11.000 | 11.000 | pending | no |
| am5x86_160 | 11.000 | 11.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 185

ID: `9041076220b662a7fb3e1ee3433e2d89aebfc2ccadeaf3f4d0ffab5be0482798`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; rol eax, 1`
Bytes: `6683c00f 66c1e804 66d1c0` (11).

Z3: **sat**. Query: `239a437e3ab278a3471bb7c4236e820d8fcdb46e22c90f41f053a36d9ffecb25`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 186

ID: `fd5bdb322bb090a523a836b42707e0d9826e156a0d4befaadc2e9eb3be9e9544`. Module: 98fe/dibeng.dll, 98se/dibeng.dll. SHA256: `b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd`.
Location: segment3 / object 3 / 0x6ff; mode 16; stage small.

Original: `add eax, 0xf ; and eax, 0xfffffff0 ; shr eax, 3`
Bytes: `6683c00f 6683e0f0 66c1e803` (12).

Alternative: `add eax, 0xf ; shr eax, 4 ; shl eax, 1`
Bytes: `6683c00f 66c1e804 66d1e0` (11).

Z3: **sat**. Query: `cc3311169f8579cfb5f0413c6da90041d3d861e8e1db74ed52372127b7ea3304`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 13.000 | 14.000 | pending | no |
| dx2 | 11.000 | 13.000 | pending | no |
| dx4 | 11.000 | 13.000 | pending | no |
| am5x86 | 11.000 | 13.000 | pending | no |
| am5x86_160 | 11.000 | 13.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 187

ID: `eed0f98e5844fbdd69dd6dc95614e852e384f121b5c764198f0e30748bd29639`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `8dfcc8a6a4d73e5c6856a385fdb77c5f9a267a50fbc19200a4bd0d34f8794245`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 188

ID: `1dc62d7fc0dc94f555c07070375a43507a8bfedc3b56f0e57a2117a36f45c117`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `d6fbc29245e0b25112dcc8761e95652ab2c5a5655d442c87f5ce6dac1212f681`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 189

ID: `d19b324aba9edf1c0095971e101323d8f5a6c68692687e2ce8e94b3e083c20bd`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `f4d40de7142182f85e5c830152096911e2a5bc8eb6fd9fd13fa027005ae3f60e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 190

ID: `5e522e1c1274e39b04733c229136d8767eccab6345295127f4f3ad5a7c4b012e`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `f4d40de7142182f85e5c830152096911e2a5bc8eb6fd9fd13fa027005ae3f60e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 191

ID: `c50dbf03b41b53731784b87f965d57b7a3089a18c4b13883fa9ebc4d8f574a26`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `8dfcc8a6a4d73e5c6856a385fdb77c5f9a267a50fbc19200a4bd0d34f8794245`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 192

ID: `8fb8bb1ef878e16455fd2b8f9b3a528d389751ab151edda678092615d25b4fd7`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `0bbe64256b6dc131a641a62f031ba8025940b85ae16f338a2c2cb7079d3f5c01`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 193

ID: `797bbee935a046ebd4c08b27916865acd15df892dd653b5a5d480a9a5241887a`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `6a188569d46348eda8c081206a44ef3899ae91b84eec8f2eecdabadd5c129080`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 194

ID: `7c6aaa0aeeef3bf37aa5ba151131b04eb96391cc2b785bf1b6bb633ea8bb4d49`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `dddc39840274c41f929c1a981b8913b7d4b46b8f074a7e29d7decb28f09dc540`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 195

ID: `302752481e1ecc69224af390d5d92b6062a06d4b41759eaeb244d03edd1bc73e`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `919aa665043acea8004349d56460b6bc92ef3c5400566ea21caec3decc930aef`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 196

ID: `341e5666a2977e5b6b7aaefe07b561f165dd05d6652559d0d95e9cd90dd13a8f`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `919aa665043acea8004349d56460b6bc92ef3c5400566ea21caec3decc930aef`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 197

ID: `e69df7272b751f2ef14f84c61d4050b9698ba74b0e753aafb8c55fe6aa573554`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `6a188569d46348eda8c081206a44ef3899ae91b84eec8f2eecdabadd5c129080`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 198

ID: `380e873c3554971e1237f3aa8a0faf09af880dd7cc88ac6043b55361d3d11316`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `6a188569d46348eda8c081206a44ef3899ae91b84eec8f2eecdabadd5c129080`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 199

ID: `fab442cf0dd1c3cfb21d9ef7775d8e5c4a625c069bff4e59bda710a53df66d55`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `e64be5d39e168786365a659eb67464149c82720b5c7fead7b3934ed574681747`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 200

ID: `429bab383549f48416cda139b488238a82a8f75dc978dbb9dffa0723364896ad`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `0e72fbe378d02acb76f71c159f4315f07109d61022c2cea38311abea8249cfc0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 201

ID: `c27a3ea7399245a2dcf56e4d758d1f933f9b164c2e4172ce4faf44256f1daf2b`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d4cff00 01f9 03c1 2d3000` (12).

Z3: **unsat**. Query: `0e72fbe378d02acb76f71c159f4315f07109d61022c2cea38311abea8249cfc0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 202

ID: `0c83b3eac45a35d7f30c03fb9f6848707e0509a1850989fac39e319b26b28a27`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d8cff00000000 01f9 03c1 2d3000` (15).

Z3: **unsat**. Query: `0e72fbe378d02acb76f71c159f4315f07109d61022c2cea38311abea8249cfc0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 203

ID: `f1bbaac3a5753fe1845a603acfa35fa58530671b893953d7476dde918451c9c6`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi] ; lea cx, [ecx + ecx*4] ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0c3f 678d0c89 03c1 2d3000` (13).

Z3: **unsat**. Query: `0e72fbe378d02acb76f71c159f4315f07109d61022c2cea38311abea8249cfc0`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 204

ID: `b0836ccbb4ad75c7f3abfb560505674f06b318de5270b1bd75fcf6743fda12fe`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `2456aef948acccb26e3b611f312503ba3004d53e22360b62f92a83ff854037f9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 205

ID: `d14eaf854f17ec41cc7cd0448c174e8c33a87821648c12d92f17547e3fdd3bd4`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `0fd7d0e47298c7d5ddf381349055807e28395dad9faebfa81dd85208598c045e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 206

ID: `0960603538e2922049d4e25b562efaf67bedb02600d919970670df67d7c182b5`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `3f76f68f7fc9b4c2e8d932c46ba12dce98e212ae140f00be5970601558726423`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 207

ID: `ffbb519822758ac97853d08a2c7774a0e0059493147ea0b03fae34e973aa77fa`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `3f76f68f7fc9b4c2e8d932c46ba12dce98e212ae140f00be5970601558726423`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 208

ID: `f1eaa50581e0a49ac0aec357ece4b39f08fce4b3d0189eb859f4c0da2b1523e7`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `2456aef948acccb26e3b611f312503ba3004d53e22360b62f92a83ff854037f9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 209

ID: `8bee8a6a11893ecd863cf8816b17b37a3bff6c8466610089f9a59623d71c1f21`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `2456aef948acccb26e3b611f312503ba3004d53e22360b62f92a83ff854037f9`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 210

ID: `80843b879d7f1f41bee4cebf86a74baafa7aadfdf4fc2be4c5c48bd9d33066eb`. Module: 98se/gdi.exe. SHA256: `cc6c5c227108e7ace5ce72b42f810f718ce8c2413acda9edfe5a6c946678a16f`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30`
Bytes: `6bcf0a 03c1 83c0d0` (8).

Z3: **sat**. Query: `a1836ab23fea21394a0faa6ad55754b99a81e6eee7da59046928a1c12f6db69e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 211

ID: `87f26b6f64089a7540893df74c94e7eb362fd9b027c07117f463ca3125b852c5`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 01d6 f7ee 03d6` (12).

Z3: **unsat**. Query: `df41d2802b6e848a80aeb691efd20b644d8b951be7aba08b4b5c5db4c417d0b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 212

ID: `ac7e75a011114e9e504bba49c4327457c49c010635948b4af734b066f4c7c825`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d3416 f7ee 03d6` (13).

Z3: **unsat**. Query: `df41d2802b6e848a80aeb691efd20b644d8b951be7aba08b4b5c5db4c417d0b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 213

ID: `e0921bb4c0049cac1b96cf86462a626a6657879be21170c5b9b4a3c804d7f31f`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d3432 f7ee 03d6` (13).

Z3: **unsat**. Query: `df41d2802b6e848a80aeb691efd20b644d8b951be7aba08b4b5c5db4c417d0b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 214

ID: `277b7d36dc8c8685ed053772523486edc1bb25c96634005cee7ce5468f1d26c4`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 03f2 f7ee 03d6` (12).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi ; add edx, esi`
Bytes: `69d2f0f1ffff 8d741600 f7ee 03d6` (14).

Z3: **unsat**. Query: `df41d2802b6e848a80aeb691efd20b644d8b951be7aba08b4b5c5db4c417d0b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 44.000 | 44.000 | pending | no |
| dx2 | 42.000 | 42.000 | pending | no |
| dx4 | 42.000 | 42.000 | pending | no |
| am5x86 | 42.000 | 42.000 | pending | no |
| am5x86_160 | 42.000 | 42.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 215

ID: `d3b8f705064c80d4e7af1eb9a3e05715ccb39ca780ea93d69ac6d1dc020075c7`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 01d6 f7ee` (10).

Z3: **unsat**. Query: `21a108adc866a52dc76b4a168ff5168b52b562b0b36317f801d7c1cfd833c135`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 216

ID: `af0a77952e73a6ee312d09196a3edf9181790b4aef764c2eb23d95ad50f2b866`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi`
Bytes: `69d2f0f1ffff 8d3416 f7ee` (11).

Z3: **unsat**. Query: `21a108adc866a52dc76b4a168ff5168b52b562b0b36317f801d7c1cfd833c135`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 217

ID: `7baa207c99b9194c575fafa2a951d4e975882ace332a22d17fb9bd5f5678b36f`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [edx + esi] ; imul esi`
Bytes: `69d2f0f1ffff 8d3432 f7ee` (11).

Z3: **unsat**. Query: `21a108adc866a52dc76b4a168ff5168b52b562b0b36317f801d7c1cfd833c135`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 218

ID: `488d7629bb71f6ac99a61510ca2ff7ea9b186767284f80162546f5d7fa6491f8`. Module: 98fe/msvcrt.dll. SHA256: `df9f2aab7f7119f214c5d743d961fde4bf324f19011fbbb7e9cf666856fba0ba`.
Location: .text / object None / 0x2df1c; mode 32; stage small.

Original: `imul edx, edx, 0xfffff1f0 ; add esi, edx ; imul esi`
Bytes: `69d2f0f1ffff 03f2 f7ee` (10).

Alternative: `imul edx, edx, 0xfffff1f0 ; lea esi, [esi + edx] ; imul esi`
Bytes: `69d2f0f1ffff 8d741600 f7ee` (12).

Z3: **unsat**. Query: `21a108adc866a52dc76b4a168ff5168b52b562b0b36317f801d7c1cfd833c135`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: none at endpoint under continuation witness.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 42.000 | 42.000 | pending | no |
| dx2 | 41.000 | 41.000 | pending | no |
| dx4 | 41.000 | 41.000 | pending | no |
| am5x86 | 41.000 | 41.000 | pending | no |
| am5x86_160 | 41.000 | 41.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 219

ID: `bdcc4ae7c8f190ea301f5a6ffbb487b3162730c87943fb541cf53073e64d4ff7`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 8ad0 6bc005` (10).

Z3: **sat**. Query: `ac3d040fa4e792f190775eb0f04d91f5bc75f70e020f74e39377fc999f19b15f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 220

ID: `297fecb139a6fece61756146f4dfb0e68d2bc8102977884c8b86760443e56f86`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 88c2 6bc005` (10).

Z3: **sat**. Query: `ac3d040fa4e792f190775eb0f04d91f5bc75f70e020f74e39377fc999f19b15f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 221

ID: `2f7c4436799fe18e29cca0f1728480f036f35bfa906f814b3445fa327f877ccf`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 09c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `ac3d040fa4e792f190775eb0f04d91f5bc75f70e020f74e39377fc999f19b15f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 222

ID: `d9084753b67bf8c8c135148275f747e1c7b8c47d5c8311908fbe12d78457666f`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b49; mode 16; stage small.

Original: `sub cx, 0x20 ; sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 2bc1 8ad0 6bc005` (10).

Alternative: `sub cx, 0x20 ; sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `83e920 29c8 21c0 8ad0 6bc005` (12).

Z3: **sat**. Query: `ac3d040fa4e792f190775eb0f04d91f5bc75f70e020f74e39377fc999f19b15f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 28.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 223

ID: `7181b2b8f0eda4ac3a415931b562ce933e7c2dab75fe5a19d18cb6b9dffb0ec1`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 8ad0 6bc005` (7).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 224

ID: `7f8df5fc8445fd3b841029113c7cfcf91b716e14061126739be2e9eee347daf8`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 88c2 6bc005` (7).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 225

ID: `c2a74679be6d71dda58f0b0a63854ccd684cc96e6195a336fa4a422403a458c0`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; or ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 09c0 8ad0 6bc005` (9).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 226

ID: `548952cc8d41cfdb1bb87123766ea10049275f6536a8f9795417567027dd6819`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; and ax, ax ; mov dl, al ; imul ax, ax, 5`
Bytes: `29c8 21c0 8ad0 6bc005` (9).

Z3: **sat**. Query: `8ed3c39a1021c49c30c48ede0ba8954e4a6ef64171e8324a7f16e943cd4e72d8`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 26.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 227

ID: `70c89a737fbcfbff25de1700ecf965f06a5743d3f95d43e76cb78c505e7f45be`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d0480` (8).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 228

ID: `6b2863aeea173ad731568ce36e07a3da7d86644083d1f8f325b4913b92dbb52d`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d448000` (9).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 229

ID: `fcfa5535d8571f0bf09316e55d8d99a3502b15c20391bc9c52d490eae02b5686`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 678d848000000000` (12).

Z3: **sat**. Query: `ffde05113e0e502d2869d059c2f622a02b4e69e5dbd0c27d6c6b325b56b49c8f`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 8.000 | pending | no |
| dx2 | 22.000 | 5.000 | pending | no |
| dx4 | 22.000 | 5.000 | pending | no |
| am5x86 | 22.000 | 5.000 | pending | no |
| am5x86_160 | 22.000 | 5.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 230

ID: `4f6f53d8d9054b4ad31f26d45b8e1c48d557ba8cbe23a4abf5dcf4f6cef15142`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment1 / object 1 / 0x1b4c; mode 16; stage small.

Original: `sub ax, cx ; mov dl, al ; imul ax, ax, 5`
Bytes: `2bc1 8ad0 6bc005` (7).

Alternative: `sub ax, cx ; mov dl, al ; or ax, ax ; lea ax, [eax + eax*4]`
Bytes: `2bc1 8ad0 09c0 678d0480` (10).

Z3: **sat**. Query: `319aae625d3149def9996e154070f4aa2b8aecc36abd577fecc00e108a58cfb4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 231

ID: `ba3d579ca83e8f6029f1716ac353465df16ab182434593788995550463b03572`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 83c030 c1e008 b020` (12).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 232

ID: `236ba81f2c0f1ddb0d89815dddd9563443f87085c6cf1de4d6334ff959780d3e`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; add ax, 0x30 ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 83c030 29d0 c1e008 b020` (12).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 11.000 | pending | no |
| dx2 | 7.000 | 7.000 | pending | no |
| dx4 | 7.000 | 7.000 | pending | no |
| am5x86 | 7.000 | 7.000 | pending | no |
| am5x86_160 | 7.000 | 7.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 233

ID: `bcccb407283a01dd5c89a21215cf6be8ff12f93185dd86f7f3d50b8d4388d9f9`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add eax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 29d0 6683c030 c1e008 b020` (13).

Z3: **sat**. Query: `6efcf98816afe504ad3b786e783dbd2b15d15014a3d14a69709fed2bcf6f8a33`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 234

ID: `4bc73d030037b4f80980b47d7d93ea3a2e1d3fdd21682e99c195f5fd867e81ba`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; lea ax, [eax + 0x30] ; sub ax, dx ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 678d4030 29d0 c1e008 b020` (13).

Z3: **sat**. Query: `6e32a74a1aad713617a3fe106ca57b2ec13b527b447a196b02667e15f494f33e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 9.000 | pending | no |
| dx4 | 7.000 | 9.000 | pending | no |
| am5x86 | 7.000 | 9.000 | pending | no |
| am5x86_160 | 7.000 | 9.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 235

ID: `bd54023806a2aa49e530d57d1bea3d63918ccf7156797bef39413a6de09c11e8`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; or ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 09c0 c1e008 b020` (14).

Z3: **sat**. Query: `5ed55cfa7cd1d5e386696527f3bbf9b043f53716a8a4029b095d9e16ebef3d89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 236

ID: `223fedeeb1a2a03ba2e08dfe57af5d0ec85b050fef2433e3a65ade9b72910cc3`. Module: 98fe/vga.drv, 98se/vga.drv. SHA256: `f32f27681625443bec80237b75f9fefb9aaa257cb47165c51a57d9eb7236af71`.
Location: segment8 / object 8 / 0x131; mode 16; stage small.

Original: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 c1e008 b020` (12).

Alternative: `xor ax, dx ; sub ax, dx ; add ax, 0x30 ; and ax, ax ; shl ax, 8 ; mov al, 0x20`
Bytes: `33c2 2bc2 83c030 21c0 c1e008 b020` (14).

Z3: **sat**. Query: `5ed55cfa7cd1d5e386696527f3bbf9b043f53716a8a4029b095d9e16ebef3d89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: AF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 11.000 | 13.000 | pending | no |
| dx2 | 7.000 | 8.000 | pending | no |
| dx4 | 7.000 | 8.000 | pending | no |
| am5x86 | 7.000 | 8.000 | pending | no |
| am5x86_160 | 7.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 237

ID: `28dc9dcf69f34bf13d302110b7529546527970bc7e08a4dbcc0533132e88917a`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 01c8 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `dde7e816d2dea75ce60be246f1ab600f40601c3e5a16e023e0d6d598e7b4aa16`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 238

ID: `8851062a40a7051380a120c04d47dcb3ba9affedd19d3171f98ecb997cce0094`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax ; inc si`
Bytes: `6bcf0a 83e830 01c8 8bf8 46` (11).

Z3: **sat**. Query: `cba77b2b8b659a315ed2d8e34212ce232a63ea0a6dc5c880be4b8279777b64f2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 239

ID: `0b8087d840b541b497303e54dc5bff7ea9a9980ed3b27f8fec5ed63dc8e9ecee`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4401d0 8bf8 46` (11).

Z3: **sat**. Query: `9b67d22f1bb18582763674ee776d62280eb1f02f85b5fdebe6b80804510f7669`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 240

ID: `01ea43c7cae32d53657672cf2dd7a79c8187302703193a57ec5545aea0f3a08a`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax ; inc si`
Bytes: `6bcf0a 678d4408d0 8bf8 46` (11).

Z3: **sat**. Query: `9b67d22f1bb18582763674ee776d62280eb1f02f85b5fdebe6b80804510f7669`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 25.000 | pending | no |
| dx4 | 24.000 | 25.000 | pending | no |
| am5x86 | 24.000 | 25.000 | pending | no |
| am5x86_160 | 24.000 | 25.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 241

ID: `eba1c32a4e8f45bc91bfdba189681b985f6e3fea7528c56569bcf6040c3073a1`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83e830 8bf8 46` (11).

Z3: **unsat**. Query: `dde7e816d2dea75ce60be246f1ab600f40601c3e5a16e023e0d6d598e7b4aa16`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 242

ID: `73c2b531d9958c93a0bbb4ee2f75135f0cb6091044069bb4d763cc124e534710`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 2d3000 8bf8 46` (11).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax ; inc si`
Bytes: `6bcf0a 03c1 83c0d0 8bf8 46` (11).

Z3: **sat**. Query: `a9f4964f6f1aeed6dfc61a593f0a66ce2487424771cf198ccb3bea7a29ecabb2`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF, PF, AF, ZF, SF, OF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 28.000 | 28.000 | pending | no |
| dx2 | 24.000 | 24.000 | pending | no |
| dx4 | 24.000 | 24.000 | pending | no |
| am5x86 | 24.000 | 24.000 | pending | no |
| am5x86_160 | 24.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 243

ID: `74555646dcea38b448b0013a57f4b1b70e81bba91653a782bcda19100be74a46`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 83e830 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 244

ID: `9f639606ee2bf8cdf8614919b6be60e34f4cc3791033ad3585e851649574ad27`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx ; mov di, ax`
Bytes: `6bcf0a 83e830 01c8 8bf8` (10).

Z3: **sat**. Query: `eda74d6fe22fff522a8fc25d9de0c558751ebff54e60b0baeb0095ae5a2e48b6`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 245

ID: `9e2cac2872dead1761324f8139c0c70a1dfa8143b9604baaa35c401bb2592a6e`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4401d0 8bf8` (10).

Z3: **sat**. Query: `ce7a7e276eac98ff90e5d507bb56392ed5f64e7ea75c68aabdfe234ad30b4348`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 246

ID: `8fc927bf469e101d2c2d6653e759c5f70cb17c550f0a61c6dfada88945870774`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30] ; mov di, ax`
Bytes: `6bcf0a 678d4408d0 8bf8` (10).

Z3: **sat**. Query: `ce7a7e276eac98ff90e5d507bb56392ed5f64e7ea75c68aabdfe234ad30b4348`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 24.000 | pending | no |
| dx4 | 23.000 | 24.000 | pending | no |
| am5x86 | 23.000 | 24.000 | pending | no |
| am5x86_160 | 23.000 | 24.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 247

ID: `ee1a9f6588243bda63b521ec168d8b21b063c7db189b20048cb56a3893a7c8aa`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 01c8 2d3000 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 248

ID: `790b016144e7e6268958d6274f8ede1cc7eb28d0740f5964509a6df08be20995`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83e830 8bf8` (10).

Z3: **unsat**. Query: `f4b758d5aef728ce5341bf7e45243fcba633e70324ce363292d7539078c311b4`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 249

ID: `b101f12b34a0ead2968a0390ce2027c053a80d9bc3084c137fb18ce200e36a7d`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 2d3000 8bf8` (10).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30 ; mov di, ax`
Bytes: `6bcf0a 03c1 83c0d0 8bf8` (10).

Z3: **sat**. Query: `6e63f0b6439e1da744f30127a86ba62271a001a045b7f25d280ffa2620023e42`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 26.000 | 26.000 | pending | no |
| dx2 | 23.000 | 23.000 | pending | no |
| dx4 | 23.000 | 23.000 | pending | no |
| am5x86 | 23.000 | 23.000 | pending | no |
| am5x86_160 | 23.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 250

ID: `1fd2cf1d2b03d93205705c6d67b911aecee4233121d9528bfde2a2830355332f`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0cff 01f9 03c1 2d3000` (11).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 251

ID: `a4c3029ba2ed5980d257460061e403044b27258e4445059215cd16189ac81c37`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d4cff00 01f9 03c1 2d3000` (12).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 252

ID: `9fb2ad3e56f5c9552a2fbb2f2106898f3476b3cffdf6459c6f6b6ad24902f5c2`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi*8] ; add cx, di ; add ax, cx ; sub ax, 0x30`
Bytes: `678d8cff00000000 01f9 03c1 2d3000` (15).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 10.000 | pending | no |
| dx2 | 22.000 | 6.000 | pending | no |
| dx4 | 22.000 | 6.000 | pending | no |
| am5x86 | 22.000 | 6.000 | pending | no |
| am5x86_160 | 22.000 | 6.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 253

ID: `988da8d59415a67680f9ec1950da281694929d8930bb23642af9ce283c185100`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `lea cx, [edi + edi] ; lea cx, [ecx + ecx*4] ; add ax, cx ; sub ax, 0x30`
Bytes: `678d0c3f 678d0c89 03c1 2d3000` (13).

Z3: **unsat**. Query: `f88a47a3b1dcb14f5460024530f80c285f63a9bbf9e5377163d6e30fbb014a89`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 12.000 | pending | no |
| dx2 | 22.000 | 8.000 | pending | no |
| dx4 | 22.000 | 8.000 | pending | no |
| am5x86 | 22.000 | 8.000 | pending | no |
| am5x86_160 | 22.000 | 8.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 254

ID: `e8c4486be1ff2de8c970d768a8b92b667d4dcf0d8d36a3f3b8581c0306f82d15`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 83e830` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 255

ID: `ba453be931c7f8dee7fdb17e78ce1b915eac511947311418fb620dee45f3dffc`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; sub ax, 0x30 ; add ax, cx`
Bytes: `6bcf0a 83e830 01c8` (8).

Z3: **sat**. Query: `51e59c62a1f92cf7067f0f64b3bacc6907db62c797de16964d5063fc99fae838`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 256

ID: `a4f5ef6d1cc3bcf162a71860ca46835cba0cd629f8896f882dd2378df271a73d`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [ecx + eax - 0x30]`
Bytes: `6bcf0a 678d4401d0` (8).

Z3: **sat**. Query: `0385c297508c7f7b6edeacb6c7629289bd0f41816abf23cec1514bf878e3650c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 257

ID: `f2fb805044d6328324bb74c7734998c674f700c7a555be183a853ef396ea99cb`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; lea ax, [eax + ecx - 0x30]`
Bytes: `6bcf0a 678d4408d0` (8).

Z3: **sat**. Query: `0385c297508c7f7b6edeacb6c7629289bd0f41816abf23cec1514bf878e3650c`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 23.000 | pending | no |
| dx4 | 22.000 | 23.000 | pending | no |
| am5x86 | 22.000 | 23.000 | pending | no |
| am5x86_160 | 22.000 | 23.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 258

ID: `ac941e1d2fee2bb3a80d142b8862e3bacdefbf8690660c22b5dbe3cd1dcff284`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 01c8 2d3000` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 259

ID: `5a7442dc2d8d8732ceb581674682e6b67d0fd5e4ce3d25972c800ad9030d4093`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 83e830` (8).

Z3: **unsat**. Query: `de9bff208633a3e55f9179c9fc6d1a1820489b7fc98b3147a8c81f8a7b63806e`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.

## Candidate 260

ID: `b7f38544368533e872e15490bd525b493fc1033b320703a3184b1c084943e20f`. Module: 98fe/gdi.exe. SHA256: `f4a166e4a73511a7e51e961af94176b56bd022fdce7a0ddb23f6cdcf86dab82e`.
Location: segment11 / object 11 / 0x23ac; mode 16; stage small.

Original: `imul cx, di, 0xa ; add ax, cx ; sub ax, 0x30`
Bytes: `6bcf0a 03c1 2d3000` (8).

Alternative: `imul cx, di, 0xa ; add ax, cx ; add ax, -0x30`
Bytes: `6bcf0a 03c1 83c0d0` (8).

Z3: **sat**. Query: `5ba48091a9ef4202c100e794412bdd4bd573676373f74552b2609eff16986d91`.
Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: CF.

| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |
|---|---:|---:|---|---|
| 386 | 24.000 | 24.000 | pending | no |
| dx2 | 22.000 | 22.000 | pending | no |
| dx4 | 22.000 | 22.000 | pending | no |
| am5x86 | 22.000 | 22.000 | pending | no |
| am5x86_160 | 22.000 | 22.000 | pending | no |

Pending: all direct/indirect/shared entries; relocations and references; instruction fetch residency or correct Windows handler recovery through continuation witness; whole sequence PIT per CPU; installed Windows behavior and stability.
