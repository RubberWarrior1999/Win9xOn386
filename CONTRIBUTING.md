# Contributing

Keep a proposed component change separate from a validated release. Identify the system, module hash, address coordinate and CPU profile, then describe the expected behavior and tests. Preserve negative results and state unresolved preconditions explicitly. A source similarity or local SMT result does not establish a Windows-wide contract.

Use original files from your own Windows media for local tests. Contribute code, recipes, proofs and relevant reports. Keep complete Windows executables, installation images, CAB payloads, ROMs, VM disks, credentials and product keys outside the repository.

The historical sources are preserved research. Many require a private lab layout and external dependencies. Do not run all archived scripts as a test suite. The portable repository checks are `python -m unittest discover -s tests -v` and `python tools/verify_publication.py`.

For an intended publication change, stage the selected files with Git, run `python tools/update_publication_manifest.py`, and stage the refreshed manifest. Then rerun the portable checks. This refresh records current file identities. It does not rewrite the historical source/publication provenance or turn a pending candidate into a validated optimization.

The project owner selected MIT for the project's original contributions. Preserve applicable third-party notices and keep their scope clear.
