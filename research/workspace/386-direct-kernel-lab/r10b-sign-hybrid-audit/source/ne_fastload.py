"""Fail-closed, on-disk Windows NE fastload auditing and private reconstruction.

Does not patch instructions, PTEs, fixup records, ordinal tables, or ISO files.
An enabled preload span includes its complete on-disk relocation table.
"""
import struct,hashlib,json
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def u16(b,p):return struct.unpack_from('<H',b,p)[0]
def parse(b,validate_chains=True):
    if len(b)<64 or b[:2]!=b'MZ':raise ValueError('not MZ')
    h=struct.unpack_from('<I',b,60)[0]
    if h+64>len(b) or b[h:h+2]!=b'NE':raise ValueError('not complete NE')
    rawshift=u16(b,h+0x32);shift=rawshift or 9
    if shift>16:raise ValueError('unsupported alignment shift')
    count=u16(b,h+0x1c);tab=h+u16(b,h+0x22)
    if not 0<count<=4096 or tab+8*count>len(b):raise ValueError('invalid segment table')
    start=u16(b,h+0x38)<<shift;length=u16(b,h+0x3a)<<shift
    out={'NE_offset':h,'linker_version':b[h+2],'target_OS':b[h+0x36],
         'module_flags':u16(b,h+0xc),'additional_flags':b[h+0x37],
         'alignment_shift_raw':rawshift,'alignment_shift_effective':shift,'logical_sector_bytes':1<<shift,
         'gangstart_units':u16(b,h+0x38),'ganglength_units':u16(b,h+0x3a),
         'fastload_enabled':bool(b[h+0x37]&8),'fastload_start':start,'fastload_length':length,
         'fastload_end':start+length,'file_size':len(b),'segments':[]}
    for j in range(count):
        at=tab+8*j;sec,cb,flags,alloc=struct.unpack_from('<4H',b,at)
        p=sec<<shift;n=cb or 65536;nr=0;fix=b''
        if p:
            if p+n>len(b):raise ValueError(f'segment {j+1} body outside file')
            if flags&0x100:
                if p+n+2>len(b):raise ValueError('truncated relocation count')
                nr=u16(b,p+n);end=p+n+2+8*nr
                if end>len(b):raise ValueError('truncated relocation table')
                fix=b[p+n:end]
        end=p+n+len(fix) if p else 0
        chain_errors=[];chain_sites=0
        if fix and not flags&8 and validate_chains:
            for k in range(nr):
                kind,relflags,source,target,to=struct.unpack_from('<BBHHH',fix,2+8*k)
                width={0:1,2:2,3:4,5:2,11:6,13:4}.get(kind&15)
                if width is None:chain_errors.append({'record':k,'reason':'unknown_source_type','type':kind});continue
                seen=set()
                while source!=65535:
                    if source in seen:chain_errors.append({'record':k,'reason':'cyclic_source_chain','source':source});break
                    seen.add(source);chain_sites+=1
                    if chain_sites>200000:raise ValueError('fixup-chain validation budget exceeded')
                    if source+width>n:chain_errors.append({'record':k,'reason':'source_field_outside_body','source':source,'width':width});break
                    if relflags&4:break
                    if source+2>n:chain_errors.append({'record':k,'reason':'chain_link_outside_body','source':source});break
                    source=u16(b,p+source)
        out['segments'].append({'index':j+1,'table_record':at,'sector_units':sec,'file_start':p,
          'file_body_size':n if p else 0,'size_field':cb,'flags':flags,'minimum_allocation_field':alloc,
          'minimum_allocation_bytes':alloc or 65536,'preload':bool(flags&0x40),'iterated':bool(flags&8),
          'fixup_count':nr,'fixup_bytes':len(fix),'fixup_chain_sites':chain_sites,'fixup_chain_errors':chain_errors,'file_end_including_fixups':end,
          'body_sha256':sha(b[p:p+n]) if p else None,'fixups_sha256':sha(fix) if fix else None,
          'inside_fastload':bool(p and start<=p and end<=start+length),
          'starts_in_fastload':bool(p and start<=p<start+length)})
    return out
def audit(b,validate_chains=True):
    a=parse(b,validate_chains);issues=[];warnings=[]
    if a['target_OS']!=2 or a['linker_version']<5:
        return {**a,'status':'not_a_supported_Windows_NE_fastload_contract','issues':[],
                'warnings':['Do not reinterpret OS/2 or old in-memory thunk fields as Windows fastload.']}
    if a['fastload_enabled']:
        if not a['fastload_length']:issues.append('enabled_zero_length')
        if not a['fastload_start']:issues.append('enabled_zero_start')
        if a['fastload_end']>len(b):issues.append('fastload_extends_beyond_EOF')
        for s in a['segments']:
            if s['iterated'] and s['file_start']:warnings.append(f"segment_{s['index']}_iterated_requires_loader_specific_review")
            if s['file_start'] and (s['preload'] or s['starts_in_fastload']) and not s['inside_fastload']:
                issues.append(f"segment_{s['index']}_body_or_fixups_outside_fastload")
    elif a['gangstart_units'] or a['ganglength_units']:
        warnings.append('disabled_fastload_has_inert_nonzero_fields')
    for s in a['segments']:
        if s['fixup_chain_errors']:issues.append(f"segment_{s['index']}_fixup_chain_invalid_or_unsupported")
    return {**a,'status':'incoherent' if issues else 'coherent','issues':issues,'warnings':warnings,'fixup_chains_validated':validate_chains}
def finalize(b,policy='reconstruct'):
    """New revision only. The caller must not overwrite a release/reference path.

    Reconstruct conservatively: retain every old byte, clone the old gangload
    region (including unknown prefix/padding), append displaced preload spans,
    and point all eligible segment records at their verified new copies. Old
    copies remain for unrelated file/resource offsets. This costs file bytes
    but does not guess that an untyped old region is reusable.
    """
    a=parse(b);h=a['NE_offset'];out=bytearray(b);moves=[]
    if a['target_OS']!=2 or a['linker_version']<5:raise ValueError('unsupported NE variant')
    if policy=='conventional':
        out[h+0x37]&=~8;struct.pack_into('<HH',out,h+0x38,0,0)
    elif policy=='reconstruct':
        if not a['fastload_enabled']:raise ValueError('no source gangload area; choose conventional explicitly')
        if not a['fastload_length'] or a['fastload_end']>len(b):raise ValueError('source gangload extent itself is not backed')
        unit=a['logical_sector_bytes'];newstart=(len(out)+unit-1)&-unit
        oldstart=a['fastload_start'];oldend=a['fastload_end'];area=bytearray(b[oldstart:oldend])
        for s in a['segments']:
            p=s['file_start'];end=s['file_end_including_fixups']
            if not p or not(s['preload'] or s['starts_in_fastload']):continue
            if s['iterated']:raise ValueError('iterated preload segment requires a separate loader proof')
            if s['inside_fastload']:offset=p-oldstart
            else:
                offset=(len(area)+unit-1)&-unit;area.extend(bytes(offset-len(area)));area.extend(b[p:end])
            newpos=newstart+offset
            if newpos//unit>65535:raise ValueError('new segment file position does not fit NE word')
            struct.pack_into('<H',out,s['table_record'],newpos//unit)
            moves.append({'segment':s['index'],'old_start':p,'new_start':newpos,'span_bytes':end-p,
                          'body_sha256':s['body_sha256'],'fixups_sha256':s['fixups_sha256']})
        area.extend(bytes(-len(area)%unit))
        if len(area)//unit>65535 or newstart//unit>65535:raise ValueError('gangload fields overflow')
        out.extend(bytes(newstart-len(out)));out.extend(area)
        out[h+0x37]|=8;struct.pack_into('<HH',out,h+0x38,newstart//unit,len(area)//unit)
    else:raise ValueError('policy must be reconstruct or conventional')
    struct.pack_into('<I',out,h+8,0)
    new=audit(out)
    if new['issues']:raise ValueError(new['issues'])
    for x,y in zip(a['segments'],new['segments']):
        for k in ['index','size_field','flags','minimum_allocation_field','body_sha256','fixups_sha256','fixup_count']:
            if x[k]!=y[k]:raise AssertionError((x['index'],k))
    return bytes(out),{'policy':policy,'input_sha256':sha(b),'output_sha256':sha(out),
       'before':audit(b),'after':new,'moves':moves,'all_segment_bodies_and_fixup_tables_exact':True,
       'instructions_or_PTEs_changed':False,'old_file_regions_retained':True}
def main():
    import argparse
    p=argparse.ArgumentParser();p.add_argument('action',choices=['audit','reconstruct','conventional']);p.add_argument('input',type=Path);p.add_argument('--output',type=Path);p.add_argument('--report',type=Path);a=p.parse_args();raw=a.input.read_bytes()
    if a.action=='audit':report=audit(raw)
    else:
        if not a.output or a.output.resolve()==a.input.resolve() or a.output.exists():p.error('a NEW output path is required')
        data,report=finalize(raw,a.action);a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(data)
    text=json.dumps(report,indent=2)+'\n'
    if a.report:a.report.write_text(text,encoding='utf-8')
    else:print(text)
if __name__=='__main__':main()
