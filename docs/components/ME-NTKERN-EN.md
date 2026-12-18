# Windows Me NTKERN component revision 1

[Español](ME-NTKERN-ES.md). The indexed recipe generates the current component directly from a matching stock file. Keep your original and select a separate output path:

```sh
python tools/apply_component.py patches/r6e/me-ntkern-vxd-c2defa5d250d.json local/stock/NTKERN.VXD --output local/current/NTKERN.VXD
```

Input SHA-256: `ab2d01dd05f9dbd3c09970c4b69702826701c166684a53b72f221ee19a66b950`.

Output SHA-256: `c2defa5d250def9b72032c322b58f7e35eb83c482db2b249fdb49cdb23bee956`. Both files are 203,994 bytes. The applicator verifies the input and reconstructed output and refuses overwrites.

The CPU guard and 386 fallback are retained. The native 486+ routine uses MOV at object 1 F860, LOCK CMPXCHG at F862, JNE F862 at F866, and JMP EE24 at F868. RET remains at EE24. The branch bytes at physical file offset 16866 are `75 FA E9 B7 F5 FF FF`. The next helper at F870 and the existing LE object dimensions and fixups are unchanged.

The direct recipe was replayed against the private stock file and matched the tested output byte for byte. Component models covered 3,840 original/current native pairs, 1,536 selectors with projected ID/AC/CPUID outcomes, and 108 paired access-permission fault/restart controls. The portable tests compare complete register, flag and target-memory results under finite interference. They use Unicorn 2.1.4 and do not establish Windows COW, object lifetime or concurrent driver behavior.

Actual 86Box CPU and Windows integration validation remain pending. The offscreen fixture preflight found an existing VM and did not launch another. Retained private ISO and installed disks are unchanged. For a private media build, use this component before CAB packing, verify the extracted output hash, and validate the complete CAB chain, installation and boot separately.

Keep the stock component and your private media/disk checkpoint for rollback. The public repository does not include Windows binaries, ISO files or VM images.
