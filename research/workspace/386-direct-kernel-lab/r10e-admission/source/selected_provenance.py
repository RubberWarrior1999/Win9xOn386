"""Bind five existing candidates to completed generator copies and actual CFGs."""
from common import *
import sys,gzip,collections,struct,types
from resources import require,sample
require('five-provenance-and-hot-form',8_000_000)
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import decode_graph,C as CAP
metadata=json.loads((D/'windows/fe-A3/generated-objects.json').read_text());objects=metadata['objects'];copies=[json.loads(x) for x in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt')];selected=read('five-candidates.json');reader=DContent();rows=[]
try:
 for candidate in selected['selected']:
  row={'id':candidate['id'],'old':candidate['old'],'new':candidate['new'],'completed_starts':candidate['completed_starts'],'bindings':[]};aggregates=collections.Counter()
  for site in candidate['sites']:
   obj=objects[site['object']];at=site['offset'];matches=[]
   for cp in copies[obj['first_copy']:obj['last_copy']+1]:
    if cp['destination_base']!=obj['base'] or not cp['completed'] or not cp['bytes_match']:continue
    start=cp['destination_offset'];end=start+cp['length']
    if start<=at<end:
     matches.append({k:cp[k] for k in ['index','phase','source','source_segment','length','destination_offset','recipe_mask','descriptor_offset']});aggregates[(cp['source_segment'],cp['source'],cp['length'],cp['recipe_mask'])]+=1
   row['bindings'].append({'object':site['object'],'offset':hex(at),'completed_starts':site['completed_starts'],'copy_matches':matches,'DF_at_entry':bool(obj['first_entry'][7]&0x400),'CS_base':obj['base'],'DS_base':obj['first_entry'][13],'ES_base':obj['first_entry'][16]})
  row['source_templates']=[{'segment':a,'offset':hex(b),'length':c,'recipe_mask':d,'bindings':n} for (a,b,c,d),n in aggregates.items()];rows.append(row)
 hot=json.loads((D/'generated-frequency-priorities.json').read_text())['hot_forms'][0];qual=json.loads((D/'windows/fe-A3/generated-code-qualification.json').read_text())['rows'];hotobjects=[objects[r['object']] for r in qual if r['code_SHA256']==hot['code_sha256']];sampleobj=hotobjects[0];raw=reader.get(sampleobj['index']);graph,scope=decode_graph(raw,CAP.CS_MODE_32,0,[sampleobj['entry']]);frequencies=collections.Counter()
 for obj in hotobjects:frequencies.update(dict(json.loads((D/f"windows/fe-A3/objects/frequency-{obj['index']:04}.json").read_text())['sites']))
 instructions=[{'offset':hex(at),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'completed_count':frequencies[at]} for at,i in sorted(graph.items())];faults=collections.Counter();faultsites=collections.Counter()
 for line in gzip.open(D/'windows/fe-A3/full-generated-PF.jsonl.gz','rt'):
  r=json.loads(line)
  if r['object'] in {b['index'] for b in hotobjects}:faults[r['error']]+=1;faultsites[r['fault'][5]]+=1
 write('selected-copy-provenance.json',{'candidates':rows,'copy_matching_scope':'Existing completed copies within each recorded generation; not proof that every indirect entry/reader is closed.','no_new_prototypes':True})
 write('hot-form-reconstruction.json',{'original_profile':hot,'object_indices':[x['index'] for x in hotobjects],'sample_object':sampleobj['index'],'entry':hex(sampleobj['entry']),'CFG':scope,'instructions':instructions,'fault_errors':dict(faults),'fault_sites':{hex(k):v for k,v in faultsites.items()},'all_faults_classified':sum(faults.values())==25640,'complete_generated_code_hex':b''.join(i.bytes for i in sorted(graph.values(),key=lambda i:i.address)).hex(),'source_snapshot':'FE-A3 frozen R10d, fresh analysis only; no new runtime claim'})
finally:reader.close()
update('hot','running','hot-form-reconstruction.json',closed='Dominant executed CFG and exact fault sites reconstructed from completed instruction counts, not attempts.');update('five','running','selected-copy-provenance.json');checkpoint('five-template-bindings-and-hot-CFG')
print(json.dumps({'sources':[{k:v for k,v in r.items() if k!='bindings'} for r in rows],'hot':instructions,'faults':dict(faults)},indent=2),flush=True);sample('five-provenance-complete',True)
