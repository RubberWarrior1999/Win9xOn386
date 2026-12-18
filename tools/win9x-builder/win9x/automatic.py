"""Identify a supported source and allocate new adjacent paths without writing."""
from pathlib import Path
from .source_identity import verify
from .util import read_json

def detect_profile(app,source):
    source=Path(source)
    if not source.is_file():raise ValueError('Elige una ISO original existente.')
    matches=[]
    for key in ('98fe','98se','me'):
        profile=read_json(Path(app)/'profiles'/(key+'.json'))
        if source.stat().st_size!=profile['source']['bytes']:continue
        try:verify(source,profile['source'])
        except ValueError:continue
        matches.append(key)
    if len(matches)!=1:raise ValueError('La ISO no coincide con ninguna edición original compatible. Consulta las identidades admitidas.')
    return matches[0]

def plan_paths(source):
    source=Path(source).resolve()
    # Keep generated basenames short even when a downloaded ISO has a long name.
    stem=source.stem[:100]+'-Win9xOn386'
    for n in range(10000):
        base=stem+('' if n==0 else '-'+str(n))
        output=source.with_name(base+'.iso');work=source.with_name(base+'-work')
        candidates=[work,output]+[output.with_suffix('.iso'+s) for s in ('.partial','.build.json','.sha256')]
        if not any(p.exists() for p in candidates):return work,output
    raise ValueError('No se encontró un nombre de salida nuevo junto a la ISO.')
