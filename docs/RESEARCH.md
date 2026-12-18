# Reading and reproducing the research

Start with the three `recovery-20261203/<system>/COMPLETE-EN.md` or `COMPLETO-ES.md` documents and `OFFSETS.md` under `research/workspace/386-direct-kernel-lab/`. The earlier six system guides are under `research/workspace/386-windows-patch-documentation/`. They retain their dates and historical claims. Consult STATUS.md for later findings.

The central instruction ledger and per-system JSON records provide encodings, module identity, phase and source JSON paths. Totals overlap across phases and are not additive instruction counts. The runtime VGA producer historically recorded 63 SHL-to-ADD sites per system. That does not mean all later arithmetic or Boolean candidates were integrated.

Use `python tools/read_research.py QUERY` to locate an artifact. To retrieve it, pass its exact listed source path and `--output NEW_FILE`. The tool checks the publication hash and never executes the retrieved source. Published bytes can differ from the original source hash after credential, product-key or personal-email redaction. The provenance index records both hashes. Original references in a historical certificate apply to the original local file, not automatically to the publication copy.

Archive members use the original relative workspace layout. The ZIPs contain authored text and research evidence only. They contain no ISO, guest HDD or complete Windows executable. Archives are split to keep individual Git objects manageable. `archive-index.json` records sizes and hashes. A source path can reside directly in the repository or inside an archive. Preserve that mapping when extracting dependencies.

The old sources often assume `C:\Users\user\Downloads`, private temporary scripts, retained Windows files and particular local tool trees. Recreate the documented layout in an isolated workspace or adapt a copy explicitly. Do not assume changing one path makes a controller safe to run. Old build scripts may create or move files and old cleanup scripts have intentionally been left private. Published scripts are historical source, not commands to execute as a batch.

When a publication hash differs from its source hash, the old certificate has not been rerun against the redacted copy. Regenerate the relevant evidence with the stated inputs before relying on that certificate for a new integration. Publication integrity checks establish the identity of the distributed artifact. They do not re-prove its Windows or architectural contract.

External dependencies vary by phase. They include Capstone, Keystone, Unicorn, Z3, pefile, Windows cabinet extraction/rebuilding tools, an i386 compiler and pinned custom 86Box builds. Their runtimes, ROMs, system libraries and vendor packages are excluded. Some generators derive their code from private prior-phase output. The omissions index documents publication exclusions but cannot supply an absent dependency. The portable `tools/` scripts need only Python's standard library.

Formal results use the stated bit width, flags and preconditions. Undefined flags are not assigned a guaranteed physical value. Synthetic memory models and permission-restart tests do not establish Windows page-fault recovery, COW, ownership or absence of asynchronous writers. CLI does not block NMI. User-mode and VxD contracts differ. Keep negative, failed and inconclusive results when adapting a fixture.

PIT results belong to the recorded CPU model, emulator hash, USE16/USE32 context, alignment, input state, timer code and trial order. They are separate from documented Intel cycle tables, physical CPU measurements and Windows throughput. Reuse profiles only after confirming the active driver, color depth and actual target execution. The archived game and graphics investigations do not provide a universal FPS claim.

This initial import has no invented Git commit history. Research phases and timestamps are documented in their original files and the import provenance. The repository's actual Git history begins with this publication.
