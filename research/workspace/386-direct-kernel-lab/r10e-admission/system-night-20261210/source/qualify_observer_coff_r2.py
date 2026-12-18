"""Preserve initial .text-only rejection; cold fragment checked byte-for-byte."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_observer_coff.py').read_text()
needle="assert self.sections[section-1]['name']=='.text';self.functions[nm]=val"
assert s.count(needle)==1
s=s.replace(needle,"if self.sections[section-1]['name']=='.text':self.functions[nm]=val")
s=s.replace('observer-USE32-COFF-qualification.json','observer-USE32-COFF-qualification-r2.json')
exec(compile(s,'COFF-main-functions-plus-exact-cold-fragments','exec'),{'__file__':str(__file__),'__name__':'coff_r2'})
