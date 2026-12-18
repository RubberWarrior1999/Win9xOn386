from pathlib import Path
T=Path(r'C:\Users\user\AppData\Local\Temp');s=(T/'win9x-r6-selector-tests.py').read_text().replace("O=R/'386-direct-kernel-lab/r6/graphics-selector'","O=R/'386-direct-kernel-lab/r6/compact-imports-strict/GLU'")
s=s.replace('      count+=1',"      for rejected in [94200,94286]:\n       assert bytes(u.mem_read(base+rejected,3))==source.get_data(rejected,3),'Rejected x3 site was modified'\n      count+=1")
s=s.replace("O/'tests.json'","O/'rejected-site-preservation-tests.json'")
exec(compile(s,'rejected-GLU-sites-remain-native','exec'),{'__name__':'rejected_GLU_site_preservation'})
