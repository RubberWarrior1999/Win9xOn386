from pathlib import Path
import sys,json,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pycdlib
rows=json.loads((OUT/'iso-build.json').read_text());results=[]
def tree(c,mode):
 files={};dirs=[]
 for path,ds,fs in c.walk(**{mode:'/'}):
  dirs.append(path)
  for name in fs:
   full=path.rstrip('/')+'/'+name;r=c.get_record(**{mode:full});files[full]=(r.extent_location(),r.data_length)
 return files,sorted(dirs)
for row in rows:
 a=pycdlib.PyCdlib();a.open(row['source_iso']);b=pycdlib.PyCdlib();b.open(row['output_iso']);items=[]
 for mode in ('iso_path','joliet_path'):
  old,od=tree(a,mode);new,nd=tree(b,mode);assert od==nd and set(old)==set(new)
  expected={x['iso_path'] if mode=='iso_path' else x['joliet_path']:(x['new_extent'],x['new_size']) for x in row['replacement_cabinets_appended']}
  changed={name for name in old if old[name]!=new[name]};assert changed==set(expected)
  for name,val in expected.items():assert new[name]==val
  items.append({'tree':mode,'file_records_verified':len(old),'directory_records_verified':len(od),'only_selected_CAB_file_extents_and_sizes_changed':True})
 # Media's actual descriptor volume sizes include the appended cabinets.
 with Path(row['output_iso']).open('rb') as f:
  for sector in range(16,64):
   f.seek(sector*2048);d=f.read(2048)
   if d[0]==255:break
   if d[0] in (1,2):assert int.from_bytes(d[80:84],'little')==int.from_bytes(d[84:88],'big')==row['output_bytes']//2048
 a.close();b.close();results.append({'system':row['system'],'checks':items,'volume_sizes_verified':True})
 print(row['system'],items)
(OUT/'iso-tree-verification.json').write_text(json.dumps(results,indent=2))
