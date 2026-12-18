"""Repeat the binder's build-dependent controls for the new UID/PE addresses."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_system_runtime_binding.py').read_text()
assert s.count('guest-system-r1/build.json')==1
s=s.replace('guest-system-r1/build.json','guest-system-r2/build.json')
assert s.count('system-runtime-binding-qualification.json')==1
s=s.replace('system-runtime-binding-qualification.json','system-runtime-binding-r2-qualification.json')
exec(compile(s,'identical-binder-controls-new-build-addresses','exec'),{'__file__':str(__file__),'__name__':'new_build_binding_controls'})
