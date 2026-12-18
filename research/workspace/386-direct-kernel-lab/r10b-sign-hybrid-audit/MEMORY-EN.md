Update: see [the final recipe audit](SUPEROPT-EN.md) for the corrected comparison, execution counts and current integration limits. The provenance-corrected NE audit is [here](NE-fastload-project-audit-classified.json).

The narrative below retains earlier investigation stages; their pending-test notes do not supersede the linked final status. Post-fixup equality refers to the common original-length segment payloads, not every appended helper byte.

# R10b: differential investigation of XBTS, #PF and fastload

The read fault at `801EAFF0h` is an NE-loader copy whose source lies outside DIBENG R3's declared fastload area. The same signature occurs on Am386 DX-40 and Cx486DLC. No PTE was artificially repaired and no exception was suppressed. A later initialization defect remains separate; no ISO has been promoted.

## Reproduction and first relevant divergence

Private hidden 86Box 7.0 interpreter runs use ASUS ISA-386C, 32 MB, Cirrus GD5422 ISA and the same seed installation. Per-run images contain unique test signatures. This is the earlier partial strict FE installation with an R3 DIBENG overlay, not a claimed complete R6e installation. There is no installed SE disk.

Stock DIBENG/Cx486DLC/Cirrus recovers all 123 observed copy faults and completes eight workloads at 640×480×8 with no API errors. R3/Cx486DLC recovers 70/71; R3/Am386/Cirrus recovers 72/73 and also produces an independently observed fatal exception. Am386/VGA completes eight phases at 4 bpp, with eight errors in the unsupported 16-bpp DIB phase; its different allocation layout does not make an out-of-buffer read valid.

The first 70 Cirrus/Cx486DLC copy-fault signatures match in CS/base/IP/CR2/CR3/error and recover. Next, stock faults recoverably on a destination write while R3 faults on an invalid source read. These are loader-copy PF records, not an exhaustive trace of every system instruction or page fault.

## Instruction and source provenance

Stock KRNL386.EXE segment 1:14F9 is `F3 66 A5`, REP MOVSD, at `013F:14F9` with CS.base=87A0h, limit=D1FFh, linear IP=9C99h. Operand size is 32; address size is 16. AX=E51Ch, CX=3947h, ESI=1A000000h, EDI=0: **SI=0** supplies the offset. DS.base=801EAFF0h; ES.base=80181000h.

The loader reads segment 5 sector 3183h and NE:32h=4. `0147:1588/158A` shifts BX/DX four times, obtaining 00031830h. `0147:158E/1591` subtracts 620h, producing 31210h for the far call to `013F:52DB`. `013F:14E4` loads DS; 14E6 already observes its invalid base; 14EC/14EE clear SI/DI.

Three independent 64-byte windows match DIBENG's file fastload contents at buffer base 801B9DE0h. The declared buffer is `[801B9DE0h,801DA760h)`. Base plus `(31830h−620h)` is exactly 801EAFF0h, **10890h beyond its end**. The intended object is DIBENG's fastload buffer; the referenced page is outside it. A separate resident owner is not invented from software bits in an absent PTE. The first dword occupies 801EAFF0h..801EAFF3h and does not cross 801EB000h.

## Full paging entries and lifetime

CR2=801EAFF0h, CR3=006B7000h, PF error=4 (user/read/not-present). Physical PDE 006B7800h contains **0101D267h**; physical PTE 0101D7A8h contains **0006A000h**. Both remain identical at handler entry, the observed later path and final capture; neighboring E9/EB entries are also 0006A000h. With P=0, remaining bits are software-owned, not evidence of a physical frame. [Intel paging reference](https://www.scs.stanford.edu/05au-cs240c/lab/i386/s05_02.htm).

| Serial | Full entry transition | Role | Previously observed instruction |
|---:|---|---:|---|
| 230422470 | `00000000` → `0006A000` | 1 | `0028:C024A52C f3ab rep stosd dword ptr es:[edi], eax` |
| 251932971 | `0006A000` → `00FB9206` | 1 | `0028:C02405EE 8902 mov dword ptr [edx], eax` |
| 251961671 | `00FB9206` → `00367227` | 1 | `0028:C0006844 8902 mov dword ptr [edx], eax` |
| 251962218 | `00367227` → `00367267` | 1 | `013F:000015BA f3ab rep stosw word ptr es:[di], ax` |
| 289661533 | `00367267` → `00000000` | 0 | `0030:0000A9EC f3ab rep stosw word ptr es:[di], ax` |
| 440942962 | `00000000` → `0006A000` | 1 | `0028:C024A52C f3ab rep stosd dword ptr es:[edi], eax` |

Role 1 means the active PDE selects the expected table page; role 0 is untyped RAM evidence. These transitions span two boot epochs. A previous boot's present allocation is not the current owner. In the failing boot, bulk initialization at C024A52C writes 0006A000h and no subsequent present transition occurs in this cell before or during the fault. The paging-disabled RAM clear is not called a Windows unmap. A/D-only transitions are distinguished from software writes; REP attribution can cover multiple cells.

## Windows handler decision

IDT[14] DWORDs `00281408 C0008E00` select `0028:C0001408`. The entry frame preserves error 4, IP14F9h, CS013Fh, EFLAGS, SP and SS. Dispatch reaches C0009718 (read CR2) and C000635A. C00063A5 reads the PTE through FFA007A8h; 63A7 masks A01h; 63AD compares 200h; 63B3 exits because the result is zero. C0009746 reads 0006A000h again; 974B skips the 800h route; 979F/97A5 repeat the A01h/200h check. A chained callback at C00535B8 tests mask47h, does not obtain 5, and returns CF=1 at C00535EE. No allocation/backing read/present PTE is observed for this source and the copy never resumes.

The stock destination-write control begins with PTE00EE0206h. Masking produces 200h; recovery installs 00225227h through `C0006844: MOV [EDX],EAX`, and the original instruction resumes after 558 instructions. This is successful paging, not a Windows failure. Terminal traces retain 8192 instructions and explicitly record their total/truncation; they do not claim to cover every later disk operation.

## Intentional XBTS probe

[Geoff Chappell](https://geoffchappell.com/studies/windows/km/cpu/precpuid.htm) describes this historical stepping test. Actual Am386 execution at 06DD:118A uses 0FA6CA with EAX=F0000000h, ECX=FF00h, EDX=0. Windows' handler at 06DD:11AA adds3 to saved IP, resumes118Dh, preserves those registers and returns AX00B1h. The caller accepts it and proceeds to the historical MUL diagnostic, which is preserved.

All four size combinations of this build's 386_0f and 486_0f opcode tables mark A6 ILLEGAL; the isolated USE16 ROM confirms #UD on both CPU models. Actual Cx486DLC Windows execution takes the earlier AC branch and skips the probe. XBTS was neither emulated nor replaced. Raw lazy interpreter flags are not treated as canonical flags; executed PCs establish the branches.

## Harness correction

The old controller queried a linear address under the current process/CR3 and could miss a live mailbox. Fifteen legacy wait results are additively reclassified invalid/pending in instrumentation-reclassification.json; independent guest exception witnesses remain valid. Discovery now reads physical RAM, checks a unique128-bit execution ID, a guest-written runtime seal and heartbeat progress, and requires exactly one live candidate. Discovery performs zero RAM writes. VirtualLock returned1 in the successful controls.

Eleven controller regressions cover CR3/process changes, residual images, passive file data, frozen mailboxes, ambiguity, wrong phases, frame reuse and heartbeat wrap. They are controller regressions, not eleven complete Windows trials. Real stock-Cirrus and VGA runs completed eight workloads. IDs cannot be reused for another execution; discovery errors and timeouts remain pending rather than OS failures.

## Evidence

Full contexts, entries, physical changes and handler histories are preserved in memory-differential-analysis.json, memory-differential/*/PF-events.json, PTE-changes.jsonl.gz and memory-pointer/*/*history.jsonl.gz. FASTLOAD-EN.md documents reconstruction, byte comparisons, the gated constructor, cross-system audit and remaining limits. ISO files, strict disks and NT projects remain unchanged.
