"""Run all original qualification gates with the measured immutable caches."""
from resources import O
from pathlib import Path
import json,sys,time,hashlib
from cached_evidence import ContentReader,DecodeCache
sys.path.insert(0,str(O.parent/'r10b-sign-hybrid-audit/source'))
from graphics_template_inventory import decode_graph,C
case=O/'windows'/sys.argv[1];reference=json.loads((case/'generated-code-qualification.json').read_text());reader=ContentReader(case);decoder=DecodeCache(decode_graph,C.__version__)
s=(O/'source/qualify_code.py').read_text().replace('from graphics_template_inventory import decode_graph,C','from graphics_template_inventory import C').replace('from object_store import read_object','')
start=s.index("(case/'generated-code-qualification.json').write_text");s=s[:start]+"assert result==reference, 'Cached result differs from original qualification'\n"
ns={'__file__':str(O/'source/qualify_code.py'),'__name__':'cached_qualification','read_object':reader.get,'decode_graph':decoder.get,'reference':reference};t=time.perf_counter()
try:exec(compile(s,'cached-qualification-with-all-gates','exec'),ns)
finally:reader.close()
result={'case':case.name,'all_original_qualification_gates_reexecuted':True,'complete_result_equal':True,'result_sha256':hashlib.sha256(json.dumps(reference,sort_keys=True).encode()).hexdigest(),'reference':'generated-code-qualification.json','CFG_calls':decoder.calls,'CFG_cache_hits':decoder.hits,'content_hits':reader.hits,'seconds':time.perf_counter()-t,'duplicate_certificate_written':False}
(case/'cached-qualification-control.json').write_text(json.dumps(result,indent=2));print(result,flush=True)
