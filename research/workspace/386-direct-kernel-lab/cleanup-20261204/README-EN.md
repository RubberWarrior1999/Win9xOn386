# Media cleanup: December 4, 2026

Removed **114 superseded images**, totaling 34,950,610,944 bytes (32.55 logical GiB). Kept the three R6e ISOs, one installed disk for each available system (FE and Me), and the newest ROM-test floppy. There was no installed SE disk. Both strict references are preserved in compressed recovery: 328.06 MiB, with decompressed-content SHA-256 verified before and after cleanup.

Observed free space increased by 39.19 GiB during deletion; this can include unrelated activity and does not subtract recovery archives created beforehand. Deleted logical bytes and recovery size are reported separately.

## Retained media

| Image | Bytes | SHA-256 |
|---|---:|---|
| [disk.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/generated-block-retired/original-am386/disk.img) | 528482304 | `61d3b5fb68b41c96e3ccfa76deaf8481e40007b591bf92ff9a4825e46d070752` |
| [micro.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/recipe-superopt/whole-kernel-fault-r3/386/micro.img) | 1474560 | `40752924ba3465f79ba1d65e2d922d94804e289a8383bed9831ee3155dc711e1` |
| [disk.img](C:/Users/user/Downloads/386-direct-kernel-lab/r10b-sign-hybrid-audit/windows-profiles/me-386-cirrus/disk.img) | 528482304 | `ec705f9b7c53ed01ee07a550c024304f69fd128cdf26c7dea3fb3d71760f794b` |
| [Windows Me - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows Me - 386 ISA R6e experimental.iso) | 454100992 | `d92eb9a60aa11140f16fd867077fddc70ad9d44d5a3fad2028710eba3aa33b3a` |
| [Windows 98 SE - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows 98 SE - 386 ISA R6e experimental.iso) | 661391360 | `8aa173fea20f572198c4a3fbec4f28cfe8abd12f8aee724b7653821349c1a52d` |
| [Windows 98 FE - 386 ISA R6e experimental.iso](C:/Users/user/Downloads/Windows 98 FE - 386 ISA R6e experimental.iso) | 658147328 | `6f0df62cde3bde0ad134bb4248d5696dae7861a466736fbbc11eaf2c23eeded1` |

The ISOs were already the newest releases; there was no older project ISO to remove. FE retains the latest `generated-block-retired/original-am386` run, which completed eight phases. Me retains `windows-profiles/me-386-cirrus`, the most recently modified diagnostic copy; this is not a claim of completed graphics validation or stable-release status. The retained floppy is `recipe-superopt/whole-kernel-fault-r3/386/micro.img`.

## Restore strict references

From PowerShell, using the project directory:

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" verify
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" restore-strict --system 98fe
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" restore-strict --system me
```

Each restore command recreates `disk.img` at its original location, verifies size/SHA-256, and refuses to overwrite an existing file. `--output` selects a new project path. Only standard Python and the two `.img.gz` files in `strict-reference-recovery` are needed; Google Drive is unnecessary.

Original restorable paths:

- `C:\Users\user\Downloads\386-direct-kernel-lab\r6\bench\98fe-glustrict-1\disk.img` — SHA-256 `4ea6f3c13a1471c41c23e7251fab136c7f818286130d52ceafb0821def486eaa`.
- `C:\Users\user\Downloads\386-direct-kernel-lab\r6\bench\me-glustrict-1\disk.img` — SHA-256 `197984f9e1670e8771fc61397828e0a669f14b91a25509995f48292a484e7ad4`.

## Regenerate ISOs

The byte-exact store, manifests, payloads and scripts in `recovery-20261203` are retained. Examples:

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" list
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" verify --release windows-98-fe-386-isa-r6e-experimental
python "C:\Users\user\Downloads\386-direct-kernel-lab\recovery-20261203\recover_iso.py" restore --release windows-98-fe-386-isa-r6e-experimental --output "C:\Users\user\Downloads\386-direct-kernel-lab\FE-R6e-restored.iso"
```

The other release IDs are `windows-98-se-386-isa-r6e-experimental` and `windows-me-386-isa-r6e-experimental`. Output must be a new file; the active ISO is never overwritten. This restores R6e exactly, including historical limitations: it does not automatically integrate new DIBENG prototypes or later private repairs. SE must be installed from its ISO for future Windows profiling; there is no recoverable installed disk.

## Repeat tests

```powershell
python "C:\Users\user\Downloads\386-direct-kernel-lab\cleanup-20261204\recover_media.py" clone-latest --system 98fe --output "C:\Users\user\Downloads\386-direct-kernel-lab\new-fe-trial"
```

Use `--system me` with another new folder if needed. The clone includes disk, configuration and NVR. It is a diagnostic snapshot, not a newly signed run. Before measuring, prepare a new run ID, runtime seal, mailbox, counters and matching private emulator. Original preparation/controllers, Python/assembly, ROMs, benchmark binaries, CFG and NVR files are retained; cleanup did not rerun them.

Deleted disks modified during a run cannot be recreated byte-for-byte from logs alone. Manifests and sources support repeating experiments in new cases; only strict baselines and ISOs have guaranteed byte-exact recovery. Older generators may reject existing directories or depend on a removed seed disk: restore the strict reference or create a new clone, then adapt a private preparer copy to that seed. Do not overwrite historical trials.

Results, screenshots, traces, hashes, SMT queries, catalogues and source files remain. Offline analysis can use retained evidence. Scripts that reread every historical FAT disk, such as `merge_recipe_profiles.py`, need regenerated trials or adaptation to extracted `matrix-report.bin`/JSON data; missing-file errors are not Windows regressions.

## Ledger and verification

[Deleted files](deleted-images.csv), [exact deletion results](deletion-results.json), [cleanup plan](cleanup-plan.json), [post-cleanup verification](cleanup-report.json), [strict recovery manifest](strict-reference-recovery/manifest.json).

Earlier preservation reports describe the pre-cleanup state. Their content hashes still apply to archived baselines, but both loose strict paths are absent until restored. This ledger records current state and recovery locations. NT4, Windows 2000, XP, Server 2003, Vista and unrelated Downloads files were untouched.
