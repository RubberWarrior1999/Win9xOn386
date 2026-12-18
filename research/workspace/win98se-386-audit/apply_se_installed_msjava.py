"""Guarded same-size MSJAVA update on the stopped original SE disk."""
from pathlib import Path
R=Path(__file__).resolve().parent
p=(R/'apply_se_installed_msxml.py').read_text()
p=p.replace('MSXML','MSJAVA').replace('msxml-before','msjava-before')
p=p.replace('len(old)==len(new)==512000','len(old)==len(new)==942080')
p=p.replace('8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07','cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045')
p=p.replace('9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e','775bdec30f7468b72f0a4e05ec062f82b46412a6f51509a2ba6f9ef01c8d7b0d')
p=p.replace("O/'installed-patch-check.json'","O/'installed-msjava-patch-check.json'")
exec(compile(p,'Guarded Windows 98 SE MSJAVA installation','exec'),{'__file__':str(R/'apply_se_installed_msjava.py')})
