# Portable executable / Ejecutable portátil

Download `Win9xOn386.exe` from the repository's Releases page. Double-click it
on a Windows 10/11 x64 host. Python, Tk and pycdlib are included; no Python
installation, administrator rights or network connection is needed to build an
ISO. The host application does not run on a 386 or inside Windows 9x.

Descarga `Win9xOn386.exe` desde Releases y ábrelo en Windows 10/11 de 64 bits.
No necesitas instalar Python. Selecciona únicamente tu ISO original compatible y pulsa Crear ISO parcheada.
El sistema y las rutas nuevas de trabajo y salida se eligen automáticamente. El arranque también se prepara desde la ISO: se conserva el de FE/SE y se reconstruye el de Me con sus archivos EBD. Los medios de Windows y sus claves
no están incluidos. El ejecutable se extrae temporalmente al iniciarse.

The source-image identities, component recipes, CPU paths and validation limits
are unchanged. This release packages the existing experimental builder; it does
not establish new guest-install or stability results. See README.md/README.es.md.

## Rebuild

Use 64-bit CPython 3.14 on Windows, with Tk installed:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.venv\Scripts\python.exe freeze.py --output C:\build\Win9xOn386
```

The result is `C:\build\Win9xOn386\dist\Win9xOn386.exe`. Build outputs and the
virtual environment belong outside the source repository. PyInstaller bundles
only the app, its own tests, profiles/recipes and runtime dependencies, never
the historical research workspace or Windows media. Distribute the accompanying
third-party license notices with the executable.

## Offline self-test

```powershell
$p = Start-Process .\Win9xOn386.exe -ArgumentList '--self-test-report', 'SELF-TEST.json' -Wait -PassThru
$p.ExitCode
Get-Content .\SELF-TEST.json
```

The check runs synthetic CAB/ISO tests, hidden Tk controls, all three bundled
profiles and the frozen GUI worker. It creates no installation media from a real
Windows ISO and starts no VM. Exit code zero and `success: true` are required.
The report states whether the runtime is frozen. GUI workers use the same EXE
and a private temporary progress log; they never invoke an external Python.

An unsigned executable is supplied. Check its SHA256 against the release
checksums. Rebuilding with different Python, dependency or Windows versions can
produce a different executable hash.
