"""Shared NE patch-plan guard: computational code can also be copied as data."""
from pathlib import Path
import json,struct,hashlib
from ne_fastload import parse,audit,sha
def recipe_table(body,start):
    rows=[];at=start
    while at+4<=len(body) and len(rows)<256:
        source,length=struct.unpack_from('<HH',body,at)
        if not 0<length<=64 or not 0<source<len(body) or source+length>len(body):break
        rows.append({'table_offset':at,'source_offset':source,'length':length,'source_hex':body[source:source+length].hex()});at+=4
    if len(rows)<8:raise ValueError('not a bounded recipe table')
    return {'start':start,'end':at,'entries':rows}
def protected_spans(certificate):
    return [(certificate['table']['start'],certificate['table']['end'],'recipe table')]+[(r['source_offset'],r['source_offset']+r['length'],f"recipe at {r['table_offset']:04X}") for r in certificate['table']['entries']]+[(r['start'],r['end'],r.get('meaning',r.get('class','observed code read/copy'))) for r in certificate.get('additional_read_spans',[])]

def verify_protected_bytes(original,modified,certificate):
    """An optimizer cannot silently change bytes a generator reads as data.

    A genuinely adapted generator needs a separate full-contract proof. This
    conservative gate has no boolean escape hatch for an uncertified edit.
    """
    if sha(original)!=certificate['original_segment_sha256']:raise ValueError('certificate original mismatch')
    bad=[]
    for lo,hi,role in protected_spans(certificate):
        if lo<0 or hi>len(original) or hi>len(modified):raise ValueError('protected span outside certified source')
        if original[lo:hi]!=modified[lo:hi]:bad.append({'start':lo,'end':hi,'role':role})
    return {'passed':not bad,'changed_protected_spans':bad,'generator_adaptation_certificate_required_for_changes':bool(bad)}
def apply_data_read_veto(code,original,records,certificate):
    if sha(original)!=certificate['original_segment_sha256']:raise ValueError('certificate does not bind this original segment')
    out=bytearray(code);result=[]
    for record in records:
        r=dict(record);lo=r['entry_rva'];hi=r['resume_rva'];hits=[{'start':a,'end':b,'role':n} for a,b,n in protected_spans(certificate) if lo<b and a<hi]
        if hits:
            out[lo:hi]=original[lo:hi];r.update(active=False,veto='code_bytes_read_as_data',protected_read_conflicts=hits,original_window_restored=True,auxiliary_bytes_retained_without_reuse=True)
        else:r['active']=True
        result.append(r)
    return bytes(out),result
def main():
    O=Path(__file__).resolve().parent.parent;P=O.parent;manifest=json.loads((P/'r3/native/build.json').read_text());reports=[]
    for system in ['98fe','98se','me']:
        row=next(r for r in manifest if r['system']==system and r['file']=='dibeng.dll');old=Path(row['source']).read_bytes();modified=(O/'fastload-reconstruction'/system/'reconstruct/dibeng.dll').read_bytes();oa=parse(old);ma=parse(modified);os=oa['segments'][4];ms=ma['segments'][4];body=old[os['file_start']:os['file_start']+os['file_body_size']]
        table=recipe_table(body,0x35b7)
        certificate={'system':system,'module':'DIBENG.DLL','segment':5,'original_module_sha256':sha(old),'original_segment_sha256':sha(body),
          'table':table,'evidence':'Packed source-WORD/length-WORD table. Source3577,length5 is read to generate the second code block at segment19:0934. Runtime writer capture qualifies the data-use path; raw constant matches alone do not approve unrelated candidates.'}
        records=next(s['sites'] for s in row['segments'] if s['segment']==5)
        changed=bytearray(modified);code=modified[ms['file_start']:ms['file_start']+ms['file_body_size']];safe,decisions=apply_data_read_veto(code,body,records,certificate);changed[ms['file_start']:ms['file_start']+len(safe)]=safe
        assert safe[:len(body)]==body,'Unexpected additional body changes outside the known R3 windows'
        assert modified[:ms['file_start']]==changed[:ms['file_start']] and modified[ms['file_start']+len(safe):]==changed[ms['file_start']+len(safe):]
        after=audit(changed);assert not after['issues'];assert all(ma[k]==after[k] for k in ['file_size','fastload_start','fastload_length','alignment_shift_raw'])
        dest=O/'template-safe-modules'/system;dest.mkdir(parents=True,exist_ok=True);(dest/'dibeng.dll').write_bytes(changed)
        certpath=dest/'read-certificate.json';certpath.write_text(json.dumps(certificate,indent=2),encoding='utf-8')
        report={'system':system,'original':str(Path(row['source'])),'input':str(O/'fastload-reconstruction'/system/'reconstruct/dibeng.dll'),'output':str(dest/'dibeng.dll'),'input_sha256':sha(modified),'output_sha256':sha(changed),'decisions':decisions,'vetoed_windows':sum(not r['active'] for r in decisions),'physical_length_fastload_positions_sizes_fixup_tables_unchanged':True,'expanded_segment5_size':ms['file_body_size'],'expanded_segment5_minimum':ms['minimum_allocation_bytes'],'full_original_segment5_prefix_restored':True,'native_templates_preserved':True,'386_UD_compatibility_requires_runtime_validation':True}
        (dest/'repair.json').write_text(json.dumps(report,indent=2),encoding='utf-8');reports.append(report)
        print(system,'vetoed',report['vetoed_windows'],'recipe rows',len(table['entries']),'same expanded layout',hex(ms['file_body_size']),flush=True)
    (O/'template-veto-summary.json').write_text(json.dumps(reports,indent=2),encoding='utf-8')
if __name__=='__main__':main()
