"""Preserve missing-Z3-path preflight; use already installed project tools."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/audit_nic_ndis_provenance.py').read_text()
needle="str(P.parent/'xp486-cpuid/tools/python')]";assert s.count(needle)==1
s=s.replace(needle,"str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]")
exec(compile(s,'NDIS-provenance-with-existing-SMT-dependency','exec'),{'__file__':str(__file__),'__name__':'ndis_r2'})
