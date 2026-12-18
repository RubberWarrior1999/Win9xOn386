# Win9xOn386

Select only your supported original ISO: the patch package, system detection, startup preparation and new output paths are integrated.

**Portable Windows application:** download the self-contained EXE from
[Releases](https://github.com/RubberWarrior1999/Win9xOn386/releases).
No Python installation is required. Windows 10/11 x64 host; experimental media
profiles. [Usage and rebuilding](tools/win9x-builder/STANDALONE.md).

A separate Windows application now builds fresh media offline from the exact supported original ISO, using native CAB verification and full ISO readback: [Win9xOn386 GUI and CLI](tools/win9x-builder/README.md). FE, SE and Me output-image checks passed, with FE built in stages from identical previously verified CABs. Guest clean-install validation remains pending.

Experimental Intel 80386 compatibility patches and binary optimization research for **Windows 98 First Edition, Windows 98 Second Edition and Windows Millennium Edition**.

[Documentación en español](README.es.md) · [Current status](docs/STATUS.md) · [Component catalog](docs/COMPONENTS.md) · [Reading index](docs/RESEARCH-INDEX.md) · [Research and reproduction](docs/RESEARCH.md) · [Distribution and license status](NOTICE.md)

This repository brings together the compatibility work, CPU detection, instruction and offset ledgers, CAB/ISO reconstruction research, graphical investigations, semantic proofs, negative results and emulator measurements from the three projects. It includes the R6e media research and subsequent R7–R10e investigations. The historical workspace is preserved as research material. Small portable tools provide hash-checked access to component patches and archived evidence.

**This is experimental work with unresolved defects.** R6e remains the retained installation-media revision. Later performance candidates are separate experiments. A fresh installation of every current media variant, long-term stability and a reproducible whole-Windows speedup have not been established. The current Me NTKERN component is included directly in the indexed recipe. Read [the current status](docs/STATUS.md) before applying any recipe.

| System | Retained media | Installed-system evidence |
|---|---|---|
| Windows 98 FE | R6e experimental | Historical installs and specific graphical/load tests. Retained private FE-A3 disk. |
| Windows 98 SE | R6e experimental | Historical user-completed installation. No installed SE disk was available for the latest Windows profiling session. |
| Windows Me | R6e experimental | Private Me12b workload completed reboot and native shutdown, with a Paint closure timeout. Its installed components are not interchangeable with an R6e ISO install. |

The 386 work covers setup and processor checks, CPU reporting, post-386 instructions such as BSWAP, XADD, CMPXCHG, CMPXCHG8B and INVLPG, VMM/VxD and user-mode contracts, and native paths for later CPUs. Not every decoded opcode is executable code. Not every reachable opcode executes on a 386. The source reports distinguish these cases.

The optimization research covers arithmetic and Boolean transformations, LEA and IMUL synthesis, USE16 prefixes and addressing, dynamic DIBENG code templates, NE fastload/gangload, space maps, helper reintegration and emulator PIT measurements. Strict and Performance contracts remain separate. Performance permits changed instruction boundaries while retaining functional, memory, exception, concurrency and privilege obligations.

Use Python 3.10 or later for the portable tools. They use the standard library.

```sh
python -m unittest discover -s tests -v
python tools/read_research.py COMPLETE-EN.md
python tools/read_research.py instructions-offsets.json
```

Component recipes are indexed in `patches/r6e/index.json`. Each binds an exact original hash and a reconstructed output hash. Supply an original component from your own media and choose a new output path.

```sh
python tools/apply_component.py patches/r6e/RECIPE.json local-media/ORIGINAL --output local-output/PATCHED
```

Replace the illustrative names with a recipe and its matching component. The recipe collection is a component-level extraction from retained local references. For full media preparation, use the separately qualified Windows builder linked above. Validation results for the generated recipes are recorded in [docs/VALIDATION.md](docs/VALIDATION.md).

`research/workspace/` contains readable historical sources and selected ledgers in their original relative layout. `research/archives/` contains the larger generated proof and result sets. `research/provenance.json.gz` maps every published artifact to its source and publication hash. `research/archive-index.json` records archive hashes. `tools/read_research.py` can retrieve a single artifact with integrity checking. Omissions and redactions are recorded separately.

No Windows installation images, original or complete modified Windows executables, CAB payload store, VM disks, product keys, emulator ROMs or authentication records are supplied. Obtain Windows and external tools separately. Historical scripts often expect the original local lab layout and additional private input files. Read the reproduction guide before running them.

The project's original code, tools and documentation use the [MIT license](LICENSE), as selected by the project owner. See [NOTICE.md](NOTICE.md) for third-party material and external dependencies. Microsoft and other third-party work retain their own conditions.
