# Windows 98 FE / SE / Me — R7 exception-equivalence audit

Client date: December 3, 2026. This is an audit, not a new patch release. No R6e OS binary or ISO was changed. Previous versions remain intact; tests ran without visible windows.

## BSWAP pairs

All 697 earlier overlapping pair windows were reviewed. Deleting the endpoint BSWAPs has **628 SMT counterexamples** at the first intervening exception checkpoint, all reproduced using actual x86 bytes in the flat 32-bit Unicorn fixture. **295** have earlier instruction-boundary evidence. Raw matches may be data; these are not 628 confirmed executed sites. Identical fault EIP is insufficient when registers or defined flags differ.

This rejects the specific endpoint-cancellation proposal, not every conceivable fusion. Eleven prefixes remain unsupported; 50 pairs use different endpoint registers, five use undefined 16-bit BSWAP, one changes the normal result and two have equal defined normal state without an operand fault. Those two have unconfirmed boundaries and fixups and are not approved. Unknown/MMX/x87 operations are now conservative checkpoints. Native BSWAP is a 486 semantic reference; the prior 386 helper's complete fault behavior is not retrospectively certified. Two synthetic fetch regressions and 18 shared-PUSHFD stack regressions demonstrate further observable differences.

## Existing Boolean proposals

Original bytes were checked for **171,703 alternatives** in 3,428 source hashes with candidates. Prior data-equivalence certificates are reused; the new gate follows conservative changed/undefined flags until a defined overwrite, observer, control transfer or possible exception. **31,225** pass a conditional local synchronous-state gate, including **701** with strong boundary evidence. These overlapping alternatives are not approved patches or additive byte savings.

The remaining categories are 69,056 potential faults before the flag join, 56,323 flag observations, 4,933 unresolved control transfers, 9,937 bounded unresolved tails and 229 relative-page boundaries. Undefined status bits are not assumed equal merely because both producers leave them undefined.

The final independent sample requires strong boundaries, no known interior direct entry and no fixup overlap. Z3 plus **3,060 injected-fault comparisons** validated 170 positive shapes. Among 180 negative shapes, 23 reproduced a difference at the real next source fault, 135 retain undefined/conservative flag uncertainty, 21 did not fault at the expected instruction in this fixture and one prefix remains unmodeled. Preliminary weak-boundary results are retained separately.

All 27,367 prior binary shapes retire fewer instructions. Actual TF execution differs at the first event for 16,247; 9,350 match initially but later boundaries remain unproved; 1,770 remove the identity's instructions. All six exact-size proposals passed 108 physical equal-length post-join fault comparisons but change the first debug stop. VDD additionally has a known interior entry. Me NVDISP.DRV segment 1 at 0x41BD is the sole strong-boundary exact-size case: `83 e0 0f 83 e0 0f` → `81 e0 0f 00 00 00`, retaining the following CMP. Six bytes are preserved, but two retirement points become one, so it is not integrated.

## Same-boundary MOVZX alternative

The NT4-inspired technique finds **1,372 raw windows across 5,498 source hashes**, including **seven strong-boundary sites**. An unchanged full-register XOR/SUB-zero immediately precedes a three-byte USE32 operand-size-prefixed register MOV. Replacing only that MOV with three-byte MOVZX preserves every instruction start/end and any third instruction.

Example: `XOR EDX,EDX; MOV DX,CX; AND EDX,0xf` becomes `XOR EDX,EDX; MOVZX EDX,CX; AND EDX,0xf`. The upper destination half is already zero. Both MOV operations preserve the flags from the identical zeroing instruction, including its actual undefined AF value; common automatic RF and exception-entry behavior is unchanged. The 44 pointwise lemmas are UNSAT under the upper-zero invariant and SAT without it. Equal counts and addresses alone are not a proof.

All 44 encoding shapes passed **792 full TF-trace comparisons**, **792 post-window fault comparisons**, **88 instruction-fetch fault comparisons**, and **126 comparisons using the real next instruction of the seven strong-boundary sites**. These are SIBBRI.386, DIDD.386, DIMAINT.386, ATI_DRAA.DRV, two VREDIR.VXD sites and ET6000.DRV. Shared system aliases and addresses are recorded per module. Complete indirect/shared entries and load-time CPU selection remain pending. Transparent debug/fault resume is covered locally; arbitrary debugger/handler register edits can invalidate the invariant.

## Independent timing calibration

Measured three-instruction bytes: `31 db 66 89 d3 83 e3 0f` versus `31 db 0f b7 da 83 e3 0f`. PIT frequency 1,193,182 Hz; 1,000 calls/sample, 16 samples/variant, 86Box interpreter, ordinary RAM, paging disabled, IRQs masked and identical call/RET/loop overhead. This is not a Windows or installed graphics-driver benchmark.

| CPU | Original PIT median | MOVZX PIT median | Harness time reduction |
|---|---:|---:|---:|
| 386 | 1311.5 | 1282.0 | 2.249% |
| dx2 | 324.0 | 324.0 | 0.000% |
| dx4 | 217.0 | 217.0 | 0.000% |
| am5x86 | 163.0 | 163.0 | 0.000% |

The Am386 difference corresponds to approximately 0.989 interpreter cycles per call with PIT quantization. Intel documents two execution clocks for register MOV and three for register MOVZX under its table assumptions. This does not itself establish a generic saving from removing 66; interpreter timing is reported separately. No Intel-hardware or whole-Windows speedup is claimed.

## Scope and reproduction

The page gate uses source RVAs/segment offsets, not observed loaded NE/LE linear bases. Loaded alignment or actual linear-page residency and CS limits must be verified separately. Fetch regressions retire the prior instruction using an unexecuted temporary translator guard page, then unmap it and inject the next architectural fetch fault. This avoids premature Unicorn translation fetch.

Unicorn hooks record pre-handler state, not complete real IDT/CR2/error-code or all #GP/#SS delivery. Memory, stack, segment and privilege operations are conservative barriers. TF matching does not certify NMI arrival at identical physical times. No new Windows boot or installation was performed. The 386 baseline helper is not fully recertified.

summary.json contains totals; proof-verification.json re-solves every referenced SMT query. source, machine, boolean, bswap and movzx-boundaries contain scripts, tests and per-module decisions. Reproduction requires the retained R6 source tree, originals and local Python Capstone/Unicorn/Z3 dependencies; the archive is not a standalone Windows distribution. unchanged-ISO-verification.json rechecks the three R6e media hashes. NT4 work was read only. audit-notes-and-attempts.json records corrected procedures and preliminary samples.

Primary references: [Intel 80386 manual, exceptions/debugging/encoding and MOV/MOVZX](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [debug exception conditions](https://www.scs.stanford.edu/nyu/04fa/lab/i386/s12_03.htm), [Z3 bit-vectors](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/).
