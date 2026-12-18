# Windows 9x experimental research evidence

Read INFORME-ES.md or REPORT-EN.md first. The catalog directory contains JSON, CSV and a readable Markdown candidate index. The source directory contains the bounded superoptimizer, the functional model, regressions, hidden ROM/PIT harnesses and export scripts. Earlier module searches and timing revisions remain separate.

This is an evidence archive, not an installer or a promoted Windows patch. No complete Windows installation medium or vendor driver is distributed as part of R9. Active ISO hashes are recorded in active-ISO-unchanged.json.

The standalone components are small generated test functions, not replacement operating-system binaries. The floppy images and payloads are private bare-metal test programs. Their PIT timings measure the pinned 86Box interpreter, not physical CPU timing or Windows throughput.

Reproduction uses the existing local lab layout and its Capstone, Keystone, Z3, Unicorn, original source corpus, emulator and ROM dependencies. Source paths intentionally refer to that workspace. The archive alone does not supply the original Windows corpus or emulator ROMs. Included supporting R8/R6 source excerpts retain those dependencies. Measurement scripts refuse to overwrite completed result folders; use a fresh output revision for a repeat.

Mandatory pending integration gates are documented explicitly. A local UNSAT proof, a recovered theoretical byte budget or a fast bare-metal fixture is not permission to reuse a Windows region or modify an ISO.
