"""Exact source checksums, with an observed SHA-256 receipt for every input."""
from pathlib import Path
import hashlib

def verify(path,expected):
    path=Path(path)
    if not path.is_file() or path.stat().st_size!=expected['bytes']:raise ValueError('Original ISO size does not match the selected profile')
    if expected.get('sha256'):
        algorithms=['sha256']
    elif expected.get('sha1') and expected.get('md5'):
        algorithms=['sha1','md5']
    else:raise ValueError('A pinned SHA-256 or both published SHA-1/MD5 checksums are required')
    checks={name:hashlib.new(name,usedforsecurity=False) for name in set(algorithms+['sha256'])}
    with path.open('rb') as source:
        for data in iter(lambda:source.read(1024*1024),b''):
            for h in checks.values():h.update(data)
    for name in algorithms:
        if checks[name].hexdigest()!=expected[name]:raise ValueError('Original ISO '+name+' checksum does not match the selected profile')
    return dict(bytes=path.stat().st_size,sha256=checks['sha256'].hexdigest(),reference_checksums={name:checks[name].hexdigest() for name in algorithms})
