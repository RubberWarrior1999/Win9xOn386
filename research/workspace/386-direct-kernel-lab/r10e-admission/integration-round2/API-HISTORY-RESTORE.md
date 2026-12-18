# Históricos API de Me9 / Me9 API history

Los exports manuales cerrados se comprimen sin pérdida en `windows/me-apps-9/API-request-ID.json.zlib`. El índice `API-HISTORY-ARCHIVE.json` conserva SHA-256 original/comprimido, tamaño, UID, metadatos del observador y fecha original. Los originales se retiraron solamente después de verificar la reconstrucción byte por byte y guardar el índice. No se modifican ISO, discos, referencias ni exports activos. Los resultados negativos y pendientes permanecen en el contenido comprimido.

Closed manual exports are losslessly archived as `windows/me-apps-9/API-request-ID.json.zlib`. The index preserves original/archive SHA-256,size,UID,observer metadata and original timestamp. Plain files were removed only after byte-exact reconstruction verification and index commit. ISOs,disks,references and active exports are excluded. Negative/pending observations remain in archived content.

Verify every archive:

```powershell
python -B -X utf8 .\source\archive_me9_api.py verify
```

Restore one specific historical JSON before rerunning its existing analyzer; substitute its exact indexed filename:

```powershell
python -B -X utf8 .\source\archive_me9_api.py restore API-request-8c75217129b191d9.json
```

Ejecutar desde `integration-round2`. La restauración verifica ambos hashes y rechaza sobrescribir un archivo divergente. Conserva una reserva de25GB y restaura solamente el export solicitado, sin reconstruir imágenes ni arrancar otra VM.

Run from `integration-round2`. Restoration checks both hashes,refuses divergent existing files,keeps25GB reserve and restores only the requested export. No disk-image regeneration or additional VM is needed.
