"""Bounded read-only FAT16 structural auditor, not a repair tool.
Checks both FATs, chain termination/ownership, directories and VFAT LFN links.
File payload checksums and application/database consistency are separate.
"""
import struct,hashlib,collections

def checksum(name):
 s=0
 for b in name:s=(((s&1)<<7)|(s>>1))+b;s&=255
 return s

def audit(stream,size):
 issues=[];warnings=[];stats=collections.Counter();owners={};all_entries=[]
 def issue(kind,**kw):
  stats['issues_'+kind]+=1
  if len(issues)<128:issues.append({'kind':kind,**kw})
 def read(a,n):
  if not(0<=a and 0<n and a+n<=size):raise ValueError(('outside image',a,n,size))
  stream.seek(a);b=stream.read(n)
  if len(b)!=n:raise ValueError(('short read',a,n,len(b)))
  return b
 mbr=read(0,512);assert mbr[510:512]==b'\x55\xaa'
 p=mbr[446:462];start,count=struct.unpack_from('<II',p,8)
 assert p[4] in [4,6,0xe] and start>0 and count>0 and (start+count)*512<=size
 boot=read(start*512,512);assert boot[510:512]==b'\x55\xaa'
 bps=struct.unpack_from('<H',boot,11)[0];spc=boot[13];res=struct.unpack_from('<H',boot,14)[0];nf=boot[16]
 nr,tot16=struct.unpack_from('<HH',boot,17);spf=struct.unpack_from('<H',boot,22)[0];total=tot16 or struct.unpack_from('<I',boot,32)[0]
 assert bps==512 and spc and not spc&(spc-1) and res and nf in [1,2] and nr and spf
 assert total<=count
 fat_start=(start+res)*bps;root=(start+res+nf*spf)*bps
 root_bytes=nr*32;data=root+(root_bytes+bps-1)//bps*bps;cb=spc*bps
 clusters=((start+total)*bps-data)//cb;assert 4085<=clusters<65525 and (clusters+2)*2<=spf*bps
 fats=[read(fat_start+i*spf*bps,spf*bps) for i in range(nf)];fat=struct.unpack('<'+'H'*(len(fats[0])//2),fats[0])
 copies_equal=all(x==fats[0] for x in fats)
 if not copies_equal:issue('FAT_copies_differ')
 if fat[0]&255!=boot[21]:issue('media_descriptor_mismatch')
 def chain(first,path):
  if first==0:return []
  result=[];seen=set();c=first
  while True:
   if not 2<=c<clusters+2:issue('chain_cluster_out_of_range',path=path,cluster=c);break
   if c in seen:issue('cyclic_chain',path=path,cluster=c);break
   seen.add(c);result.append(c)
   if c in owners and owners[c]!=path:issue('cross_link',path=path,other=owners[c],cluster=c)
   else:owners[c]=path
   nxt=fat[c]
   if nxt>=0xfff8:break
   if nxt==0:issue('chain_ends_free',path=path,cluster=c);break
   if nxt==0xfff7:issue('chain_enters_bad',path=path,cluster=c);break
   if 0xfff0<=nxt<=0xfff6:issue('chain_enters_reserved',path=path,cluster=c);break
   c=nxt
  return result
 def lfn_validate(parts,short,path):
  if not parts:return
  ordinal=parts[0][0]&31
  valid=bool(parts[0][0]&64) and ordinal==len(parts) and 1<=ordinal<=20
  valid=valid and all((e[0]&31)==len(parts)-j and not e[0]&0xa0 and e[11]==15 and e[12]==0 and e[26:28]==b'\0\0' and e[13]==checksum(short) and bool(e[0]&64)==(j==0) for j,e in enumerate(parts))
  units=[]
  for e in reversed(parts):units+=list(struct.unpack('<5H',e[1:11]))+list(struct.unpack('<6H',e[14:26]))+list(struct.unpack('<2H',e[28:32]))
  if 0 in units:
   at=units.index(0);valid=valid and all(u==0xffff for u in units[at+1:]);units=units[:at]
  else:valid=valid and all(u!=0xffff for u in units)
  valid=valid and 0<len(units)<=255
  if not valid:issue('LFN_link_or_padding',path=path,fragments=len(parts))
  stats['LFN_names']+=1
 def entries(raw,path,current,parent):
  pending=[];names=set();children=[];dot=dotdot=False;end=False
  for off in range(0,len(raw),32):
   e=raw[off:off+32];assert len(e)==32
   if e[0]==0:
    if pending:issue('orphan_LFN_before_end',path=path)
    end=True;break
   if e[0]==0xe5:pending=[];stats['deleted_slots']+=1;continue
   if e[11]==15:pending.append(e);continue
   short=e[:11];base=short[:8].decode('cp437').rstrip();ext=short[8:].decode('cp437').rstrip()
   name=base+('.'+ext if ext else '');full=path+('/' if path else '')+name
   lfn_validate(pending,short,full);pending=[]
   cl=struct.unpack_from('<H',e,26)[0];sz=struct.unpack_from('<I',e,28)[0];attr=e[11]
   if attr&8:
    stats['volume_labels']+=1
    if cl or sz:issue('allocated_volume_label',path=full)
    continue
   key=name.casefold()
   if key in names:issue('duplicate_short_name',path=full)
   names.add(key)
   if attr&0xc0:issue('reserved_attributes',path=full,attr=attr)
   if name in ['.','..']:
    if not current:issue('dot_in_root',path=full)
    expected=current if name=='.' else parent
    if cl!=expected or not attr&16 or sz:issue('dot_parent_mismatch',path=full,cluster=cl,expected=expected,size=sz,attr=attr)
    if name=='.':dot=True
    else:dotdot=True
    continue
   chainlist=chain(cl,full)
   if attr&16:
    stats['directories']+=1
    if not cl:issue('directory_without_cluster',path=full)
    if sz:issue('directory_nonzero_size',path=full,size=sz)
    if chainlist:children.append((full,cl,current,chainlist))
   else:
    stats['files']+=1;stats['file_bytes']+=sz
    if sz>len(chainlist)*cb:issue('file_chain_too_short',path=full,size=sz,chain_bytes=len(chainlist)*cb)
    if len(chainlist)>(sz+cb-1)//cb:
     stats['files_with_extra_allocated_clusters']+=1
     if len(warnings)<32:warnings.append({'kind':'extra_allocation_not_automatically_corruption','path':full,'size':sz,'chain_bytes':len(chainlist)*cb})
   all_entries.append((full,attr,cl,sz))
  if pending and not end:issue('orphan_LFN_at_directory_end',path=path)
  if current and (not dot or not dotdot):issue('missing_dot_entries',path=path,dot=dot,dotdot=dotdot)
  return children
 work=entries(read(root,root_bytes),'',0,0);visited=set()
 while work:
  path,c,parent,ch=work.pop()
  if c in visited:issue('directory_revisit',path=path,cluster=c);continue
  visited.add(c)
  assert len(visited)<=clusters
  raw=b''.join(read(data+(k-2)*cb,cb) for k in ch)
  work.extend(entries(raw,path,c,parent))
 free=[c for c in range(2,clusters+2) if fat[c]==0]
 bad=[c for c in range(2,clusters+2) if fat[c]==0xfff7]
 reserved=[c for c in range(2,clusters+2) if 0xfff0<=fat[c]<=0xfff6]
 allocated=[c for c in range(2,clusters+2) if fat[c] not in [0,0xfff7] and not 0xfff0<=fat[c]<=0xfff6]
 orphan=[c for c in allocated if c not in owners]
 if orphan:issue('unowned_allocated_clusters',count=len(orphan),first32=orphan[:32])
 if reserved:issue('reserved_cluster_markers',count=len(reserved),first32=reserved[:32])
 entries_digest=hashlib.sha256(repr(sorted(all_entries)).encode()).hexdigest()
 return {'format':'FAT16','partition_start_sector':start,'partition_sectors':count,'BPB_total_sectors':total,
  'bytes_per_cluster':cb,'clusters':clusters,'FAT_copies_equal':copies_equal,
  'FAT_SHA256':[hashlib.sha256(b).hexdigest() for b in fats],
  'FAT_entry1':hex(fat[1]),'volume_clean_shutdown_bit':bool(fat[1]&0x8000),'volume_no_IO_error_bit':bool(fat[1]&0x4000),
  'free_clusters':len(free),'bad_clusters':len(bad),'owned_clusters':len(owners),'orphan_clusters':len(orphan),
  'entry_structure_SHA256':entries_digest,'statistics':dict(stats),'issues':issues,'warnings':warnings,
  'structural_checks_passed':not issues,'file_payload_or_database_consistency_certified':False,
  'LFN_scope':'ordinal chain, last flag, checksum against short name, type, first-cluster field, UTF16 length and terminator padding; no Unicode normalization assumption',
  'disk_written':False}
