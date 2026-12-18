"""Adapt the previously tested Me helper-detour builder to exact SE binaries."""
from pathlib import Path
R=Path(__file__).resolve().parent
p=(R.parent/'winme-386-audit/patch_msxml_atomics70.py').read_text()
replacements={
 'two captured 486-only atomic helpers':'two statically verified 486-only atomic helpers in SE',
 "out=root/'reports/install-386-v2/boot-failure/runtime-patch'":"out=root/'reports/se-msxml-load-error/runtime-patch';out.mkdir(exist_ok=True)",
 "source=out.parent/'rundll32-kernel32-live/modules/WINDOWS/SYSTEM/MSXML.DLL'":"source=out.parent/'MSXML.DLL'",
 "0x1100 and imports[b'GetProcAddress']==0x10f8":"0x11a0 and imports[b'GetProcAddress']==0x117c",
 '0xd5f6':'0x194b','0xd608':'0x13d5',
 'b80000f6bf':'b80000f7bf','0xbff60000':'0xbff70000',
 "'original_fault_pc':'0x77bed602','root_exception':'C000001D','secondary_failure':'recursive MSVCRT40 exception filter leading to stack overflow and KERNEL32 page fault',":"'observed_error':'Windows Update cannot load MSXML.DLL during SE final setup','root_exception_captured':False,",
 "['0x77be0000','0x10000000']":"['0x79350000','0x10000000']",
 'use previously patched 386-compatible kernel implementations':'use original SE KERNEL32 APIs, whose live dispatch was verified to select existing 386 VxD implementations',
 'original=source.read_bytes();':"original=source.read_bytes();assert hashlib.sha256(original).hexdigest()=='8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07';"
}
for old,new in replacements.items():
 assert old in p,old
 p=p.replace(old,new)
(R/'patch_se_msxml_atomics.py').write_text(p)
