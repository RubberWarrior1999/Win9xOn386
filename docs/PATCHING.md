# Applying retained component changes

Use the original files from your own installation media. Select the OS and component in `patches/r6e/index.json`. Hashes identify versions exactly. A matching filename alone is insufficient.

Run `tools/apply_component.py` without `--output` first. It reconstructs the target in memory and checks its SHA-256. Add `--output` with a new file path to write it. The applicator refuses a different original, invalid copy ranges, an incorrect target hash, an existing output or the input path as output. Keep the original untouched.

A recipe copies unchanged ranges from the supplied original and emits the changed literal ranges. It does not run guest code, modify a live Windows installation, grant kernel access or bypass memory protections. Each generated recipe was replayed against its retained local source and compared byte for byte to the retained component target during publication preparation.

These targets represent historical experimental component references. The collection does not certify every module against a new full R6e Setup. Read the index and status before applying a target. The current [Me NTKERN recipe](components/ME-NTKERN-EN.md) reconstructs its current revision directly from the matching stock component. No additional component step is required. Retained private ISO files have not been rebuilt; Windows integration validation remains pending.

Several historical build phases used different inputs or appended helpers. NE segment offsets, LE object offsets, PE RVA and physical file offsets are distinct. Use the matching phase record and source hash. Never transplant an offset to another OS version by filename or apparent similarity.

For a complete private media rebuild, the historical sources cover the CPU selectors, individual module changes, complete CAB logical-folder chains, reserved fields, checksums, ISO9660/Joliet and interactive El Torito boot. Those scripts also depend on local files, tools, prior phases and staging directories. They are archived laboratory programs and are not an immediately portable installer. Do not run cleanup scripts or reuse old controller identifiers as part of a build.

Exact local ISO rollback used `recovery-20261203/recover_iso.py` plus a deduplicated private payload/layout store. The store contains Windows data and is not distributed here. Its three retained identifiers are `windows-98-fe-386-isa-r6e-experimental`, `windows-98-se-386-isa-r6e-experimental` and `windows-me-386-isa-r6e-experimental`. The public historical documents explain the process, but downloading this repository alone does not recreate that private store. Keep your own originals and backups.
