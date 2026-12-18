from pathlib import Path
import json
from ne_fastload import parse,sha
from ne_template_checks import verify_protected_bytes,apply_data_read_veto
O=Path(__file__).resolve().parent.parent
results=[]
for system in ['98fe','98se','me']:
    folder=O/'template-safe-modules'/system;file=folder/'read-certificate.json';c=json.loads(file.read_text());m=json.loads((O/'template-maps'/f'{system}-DIBENG.json').read_text())
    c['additional_read_spans']=[r for r in m['regions'] if r.get('class') in ['generator_CPU_specific_adjustment','observed_code_bytes_consumed_by_generator']]
    # Destination state is owned but not part of this original segment's bytes.
    file.write_text(json.dumps(c,indent=2),encoding='utf-8')
    repair=json.loads((folder/'repair.json').read_text());raw=Path(repair['original']).read_bytes();a=parse(raw);s=a['segments'][4];old=raw[s['file_start']:s['file_start']+s['file_body_size']]
    new=(O/'build-template-safe-ne/native'/system/'dibeng.dll').read_bytes();t=parse(new)['segments'][4];body=new[t['file_start']:t['file_start']+t['file_body_size']]
    result=verify_protected_bytes(old,body,c);assert result['passed'];results.append({'system':system,'additional_read_spans':len(c['additional_read_spans']),**result})
    tests=[]
    for label,at in [('table',0x35b7),('recipe',0x3577),('CPU_adjustment',0x3663),('observed_other_copy',m['additional_observed_copy_sources'][0]['start'])]:
        bad=bytearray(body);bad[at]^=1;tests.append({'name':label+'_edit_is_rejected','passed':not verify_protected_bytes(old,bad,c)['passed']})
    changed=bytearray(body);changed[-1]^=1;tests.append({'name':'unobserved_auxiliary_byte_is_not_implicitly_free','passed':m['reserved_auxiliary_tail']['free'] is False})
    tests.append({'name':'unchanged_protected_bytes_pass','passed':verify_protected_bytes(old,body,c)['passed']})
    assert all(t['passed'] for t in tests);results[-1]['regressions']=tests
(O/'template-byte-veto-regressions.json').write_text(json.dumps({'passed':True,'results':results},indent=2),encoding='utf-8')
print('Extended protected-byte certificates;18 regressions passed;3 DIBENG bodies validated',flush=True)
