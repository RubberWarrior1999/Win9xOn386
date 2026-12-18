"""Rebuild a FAT12 startup floppy from hash-pinned files in the user's ISO.

Only geometry, file layout and project-authored text are supplied by this code.
The boot-sector code and DOS binaries are read from the original medium.
"""
from pathlib import Path
import hashlib,struct
from . import fdi
from .util import check_file,write_json,within

def fat12(template,files):
    if len(template)!=512 or template[510:]!=b'\x55\xaa':raise ValueError('Invalid boot-sector template')
    boot=bytearray(template)
    struct.pack_into('<HBHBHHBH',boot,11,512,1,1,2,224,2880,0xf0,9)
    struct.pack_into('<HHII',boot,24,18,2,0,0);boot[36:39]=b'\0\0\x29'
    struct.pack_into('<I',boot,39,0x38602026);boot[43:54]=b'WIN9X386   ';boot[54:62]=b'FAT12   '
    image=bytearray(1474560);image[:512]=boot;fat=bytearray(9*512);fat[:3]=b'\xf0\xff\xff';cluster=2;names=set()
    if not files or files[0][0]!='IO.SYS' or len(files)>224:raise ValueError('Invalid DOS root layout')
    for i,(name,data,attr) in enumerate(files):
        parts=name.split('.')
        if len(parts)!=2 or not 1<=len(parts[0])<=8 or not 1<=len(parts[1])<=3 or any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_' for c in ''.join(parts)) or name in names:raise ValueError('Invalid or duplicate DOS filename')
        names.add(name);count=(len(data)+511)//512
        if not count or cluster+count>2849:raise ValueError('Startup floppy is full')
        first=cluster
        for n in range(count):
            current=first+n;value=0xfff if n==count-1 else current+1;at=current*3//2
            if current&1:fat[at]=(fat[at]&15)|((value&15)<<4);fat[at+1]=value>>4
            else:fat[at]=value&255;fat[at+1]=(fat[at+1]&0xf0)|(value>>8)
        at=33*512+(first-2)*512;image[at:at+len(data)]=data
        entry=bytearray(32);entry[:11]=(parts[0].ljust(8)+parts[1].ljust(3)).encode('ascii');entry[11]=attr
        struct.pack_into('<H',entry,24,((2000-1980)<<9)|(9<<5)|14);struct.pack_into('<HI',entry,26,first,len(data))
        image[19*512+i*32:19*512+(i+1)*32]=entry;cluster+=count
    image[512:10*512]=fat;image[10*512:19*512]=fat
    validate(bytes(image),files)
    return bytes(image)

def validate(image,files):
    if len(image)!=1474560 or image[512:10*512]!=image[10*512:19*512]:raise ValueError('Invalid FAT copies')
    fat=image[512:10*512];used=set()
    for i,(name,expected,attr) in enumerate(files):
        entry=image[19*512+i*32:19*512+(i+1)*32];base,ext=name.split('.')
        if entry[:11]!=(base.ljust(8)+ext.ljust(3)).encode('ascii') or entry[11]!=attr:raise ValueError('Root entry changed')
        first,size=struct.unpack_from('<HI',entry,26);data=bytearray();current=first
        while current<0xff8:
            if not 2<=current<=2848 or current in used:raise ValueError('Cross-linked or invalid FAT chain')
            used.add(current);at=33*512+(current-2)*512;data.extend(image[at:at+512]);at=current*3//2
            value=fat[at]|(fat[at+1]<<8);current=(value>>4 if current&1 else value)&0xfff
        if size!=len(expected) or data[:size]!=expected or len(data)-size>=512:raise ValueError('Startup payload readback mismatch')

def reconstruct(source,records,work,rule):
    work=Path(work)/'startup-reconstruction';work.mkdir()
    if rule.get('format')!='win9xon386-startup-v1':raise ValueError('Unknown startup recipe')
    inputs={};rows={}
    for row in records:
        key=row['logical'].casefold()
        if key in rows:raise ValueError('Ambiguous startup source')
        rows[key]=row
    with Path(source).open('rb') as stream:
        for key,identity in rule['inputs'].items():
            row=rows.get(key.casefold())
            if not row or row['bytes']!=identity['bytes'] or row['sha256']!=identity['sha256']:raise ValueError('Startup input identity mismatch: '+key)
            stream.seek(row['offset']);data=stream.read(row['bytes']);path=work/Path(key).name.upper()
            with path.open('xb') as out:out.write(data)
            check_file(path,identity);inputs[path.name]=path
    extracted={}
    for cab in sorted({item['cabinet'] for item in rule['files'] if 'cabinet' in item}):
        names=[item['member'] for item in rule['files'] if item.get('cabinet')==cab]
        out=work/(cab+'-files');result=fdi.extract(inputs[cab],out,names);write_json(work/(cab+'-FDI.json'),result)
        if not result['Microsoft_FDICopy_success'] or result['callback_errors'] or {x['name'].casefold() for x in result['extracted']}!={n.casefold() for n in names}:raise ValueError('Startup CAB extraction failed')
        for item in result['extracted']:extracted[(cab,item['name'].casefold())]=out/item['name']
    spec=rule['template'];raw=inputs[spec['input']].read_bytes();at=spec['offset'];template=raw[at:at+512]
    if at<0 or len(template)!=512 or hashlib.sha256(template).hexdigest()!=spec['sha256']:raise ValueError('Startup template mismatch')
    files=[]
    for item in rule['files']:
        if 'text' in item:data=item['text'].encode('ascii')
        else:
            path=extracted[(item['cabinet'],item['member'].casefold())];check_file(path,item);data=path.read_bytes()
        files.append((item['name'],data,item.get('attributes',0x20)))
    image=fat12(template,files)
    if hashlib.sha256(image).hexdigest()!=rule['output_sha256']:raise ValueError('Rebuilt startup image identity mismatch')
    write_json(work/'RECONSTRUCTION.json',dict(bytes=len(image),sha256=rule['output_sha256'],all_payloads_readback=True,Windows_payloads_from_source_ISO=True))
    return image
