# Credits and dependencies

Win9xOn386 is maintained by RubberWarrior1999 with Codex assistance. Original code, component recipes and documentation use the repository's MIT license.

The application adapts the original project's Vista/Windows 7 Legacy ISO Builder structure: one CLI/GUI engine, exact source identities, declarative component changes, independent outputs, resource budgets, a certified mastering checkpoint and full readback. `util.py` and `fixed_dates.py` reuse original project infrastructure. The component applicator is the project's portable hash-bound recipe engine. CAB reconstruction and FDI bindings adapt the original Win9x laboratory tools.

[Bob Pony's Win7on486](https://github.com/TheBobPony/Win7on486) provided methodological inspiration for an offline patch-and-build workflow. This application does not reuse its Windows 7 machine-code patches, WIM pipeline or synthetic ACPI implementation. Windows 9x uses its own independently developed component recipes and CAB/floppy-media pipeline.

`pycdlib` 1.22.0 is an external dependency under its own LGPL-2.1 terms. It is installed separately and is not vendored in this package. The Windows host's `Cabinet.dll` and CRT are operating-system dependencies, supplied by Windows and not redistributed here. Microsoft media, code, fonts and startup-disk files retain their own conditions; none is relicensed by this project.
