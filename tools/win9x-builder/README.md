# Win9xOn386

An offline Windows application for preparing Windows 98 FE, Windows 98 SE and Windows Me installation media for the project's 386 compatibility profiles.

[Español](README.es.md)

The window and CLI share the same engine. In the portable EXE, select only the supported original ISO and click Create ISO. The system profile is identified by size and cryptographic identity; new workspace and output names are chosen next to the source, avoiding existing files. Patch recipes and startup instructions are bundled. No separate patch package or floppy image is needed. The original ISO is read only.

## Requirements

- Portable EXE: Windows 10/11 x64; Python is included. Running from source instead requires Python 3.12+ and Tkinter.
- `pycdlib==1.22.0`. Install it yourself with `python -m pip install -r requirements.txt`, or pass an existing module directory with `--python-modules`.
- Your matching English original ISO. The accepted SHA-256 identities are listed in `profiles/*.json` and by `--list-profiles`. Every run records the observed input SHA-256; each patched component also requires its exact SHA-256. Other discs and languages are rejected.
- Startup is prepared automatically: FE/SE preserve the boot floppy from the verified original ISO; Me reconstructs a FAT12 floppy from the native Emergency Boot Disk members in BASE2.CAB and the boot-sector template in FORMAT.COM. DOS binaries and boot code are extracted from your ISO, never shipped in the application.
- Space for affected cabinet folders, native extraction checks and the new ISO, plus the configured reserve. The default reserve is 10 GiB and the default workspace budget is 8 GiB.

The host's standard `Cabinet.dll` handles extraction. MSZIP encoding and ISO construction run in Python. No 7-Zip, WIM tools, administrator access or automatic dependency downloads are required by the builder.

## Use

Double-click the release EXE. To launch from source, open `Abrir-Win9xOn386.cmd` or run:

```sh
python build_iso.py --gui
```

For a command-line build:

```sh
python build_iso.py --profile 98se --source original.iso --work new-work --output current.iso
python build_iso.py --profile me --source original-me.iso --work new-me-work --output current-me.iso
```

The work directory and output must be new and independent of the source. The builder checks input identities before creating its workspace. A failed run keeps its logs, candidates and state. Use a new workspace for a component/CAB retry.

After all components and CAB folders pass, `MASTER-INPUTS.json` records the source, file map, startup image and every replacement identity. If only ISO mastering needs another attempt:

```sh
python build_iso.py --resume-master new-work --output another-current.iso
```

Resume verifies those inputs and performs only mastering. It never repeats component or CAB modifications. An incomplete `.partial` ISO is retained for diagnosis and is never silently overwritten.

## Automatic one-input mode

```sh
python build_iso.py --auto --source original.iso
```

The graphical interface uses this mode. The same-folder output receives `-Win9xOn386.iso`; existing output, sidecar and workspace names are skipped. Use a writable folder. All source identities and component hashes remain mandatory. The original FE/SE startup bytes are retained; Me uses only its own EBD kernel (`winboot.ebd`), shell and ATAPI CD driver. The EBD kernel already supplies XMS, so a duplicate HIMEM driver is not loaded. No owner, organization or product key is injected.

## Construction and validation

The builder uses the project's current component recipes and guarded Setup executables. It retains guest CPU selection for the 386 and the original native routes for 486 and later CPUs. It does not add a product key, owner or organization. Setup remains interactive.

Every affected complete logical CAB folder is extracted, patched and rebuilt. Original member names, timestamps, attributes, folder indices and continuation relationships are preserved. Native FDI readback checks every affected folder member, including unchanged files. A layout is admitted only when all expected bytes match.

The new image preserves original ISO9660 paths and Joliet aliases. Unchanged files stream from read-only source extents rather than accumulating another full extracted disc. Before finalizing, the engine reads back every original namespace path and payload hash, the floppy image and the El Torito catalog. Hashes, stage logs and build reports remain beside the output and in the workspace.

Complete output ISO readback passed for FE, SE and Me. Native FDI verified 16/29/34 patched components and 1191/719/1503 folder members respectively. The supported FE source is `en_windows_98_first_edition_x86_dvd.iso`, 654219264 bytes, SHA-256 pinned in its profile. FE was assembled in stages using previously verified CABs after every source CAB matched exactly by SHA-256; a new single-pass FE Builder run was not completed. SE and Me passed single-pass builds. No additional media was downloaded by the application.

These are experimental compatibility media. Construction, host-side CAB checks and a valid boot catalog are separate from guest boot, a clean installation, physical hardware and prolonged stability. See `STATUS.json` for the actual qualification results. Existing research ISO and installed disks are not replaced by this application.

Original contributions use [MIT](LICENSE). See [credits and dependencies](CREDITS.md). No Windows ISO, CAB, executable, startup floppy, product key, VM disk or emulator ROM is included in this source package.

The earlier component-only qualification remains as additional evidence; complete-disc readback was subsequently performed with the newly supplied input.

Version 1.1 integrates one-input source detection and startup preparation. Its exact qualification and the distinction from prior image-build results are recorded in [INTEGRATED-VALIDATION.json](INTEGRATED-VALIDATION.json). Me uses the native Emergency Boot Disk kernel, not the installed-system kernel; final startup was rebuilt from the source and remastered using unchanged FDI-certified CABs. No new clean installation is claimed.
