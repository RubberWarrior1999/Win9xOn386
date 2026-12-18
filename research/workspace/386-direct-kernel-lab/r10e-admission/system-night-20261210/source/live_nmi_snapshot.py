"""Read-only, bounded snapshot. Never installs a handler or injects an NMI."""
from pathlib import Path
import json,struct,hashlib
N=Path(__file__).resolve().parents[1]
u32=lambda b,a=0:struct.unpack_from('<I',b,a)[0]
def templates(reader,cr3,module,bases):
 rows=[]
 for w in module['windows']:
  expected=bytearray.fromhex(w['bytes'])
  for f in w['HIGHLOW_internal_fields']:
   o,a=f['target'];assert o in bases
   struct.pack_into('<I',expected,f['offset'],(bases[o]+a)&0xffffffff)
  address=bases[w['object']]+w['offset'];actual,walk=reader.read(cr3,address,w['length'])
  assert actual==expected,('NMI native template mismatch',w['label'],hex(address))
  rows.append({'label':w['label'],'linear':address,'bytes':actual.hex(),'SHA256':hashlib.sha256(actual).hexdigest(),'walk':walk})
 return rows
def capture(reader,cr3):
 contract=json.loads((N/'Me11-live-NMI-byte-contract.json').read_text());candidates={'VMM':[],'PARITY':[]};rejected=[];hits=set()
 # Seven-byte overlap also covers signatures straddling a physical read chunk.
 for at in range(0,reader.ram,65529):
  data=reader.physical(at,min(65536,reader.ram-at))
  for name,module in [(k,contract[k]) for k in candidates]:
   signature=name.encode().ljust(8,b' ');pos=data.find(signature)
   while pos>=0:
    pa=at+pos-12;key=(name,pa)
    if key not in hits:
     hits.add(key)
     try:
      assert 0<=pa and pa+60<=reader.ram
      b=reader.physical(pa,60);meta=module['DDB']
      assert int.from_bytes(b[4:6],'little')==int(meta['SDK'],16)
      assert int.from_bytes(b[6:8],'little')==int(meta['device_ID'],16)
      assert u32(b,0x34)==meta['service_count']
      control=u32(b,0x18);base=control-meta['control'][1];assert base>=0x80000000
      linear=base+meta['offset'];mapped,dw=reader.translate(cr3,linear);assert mapped==pa
      live,_=reader.read(cr3,linear,60);assert live==b
      row={'DDB_physical':pa,'DDB_linear':linear,'DDB_bytes':b.hex(),'DDB_walk':dw,'object1_base':base}
      if name=='VMM':
       table=u32(b,0x30);assert table==base+meta['service_table'][1]
       entries,tw=reader.read(cr3,table+0x16*4,8);getter,setter=struct.unpack('<2I',entries)
       base6=getter-0x199a;assert setter==base6+0x19a1
       row['windows']=templates(reader,cr3,module,{1:base,6:base6})
       default=base6+0x19a7;ret,rw=reader.read(cr3,default,1);assert ret==b'\xc3'
       row.update(object6_base=base6,service_table=table,service_entries=entries.hex(),service_walk=tw,
        default_handler=default,default_handler_walk=rw)
      else:row['windows']=templates(reader,cr3,module,{1:base})
      candidates[name].append(row)
     except (AssertionError,ValueError) as ex:
      if len(rejected)<32:rejected.append({'name':name,'physical_signature':at+pos,'reason':str(ex)})
    pos=data.find(signature,pos+1)
 assert len(candidates['VMM'])==1,('resident VMM not unique',len(candidates['VMM']))
 assert len(candidates['PARITY'])<=1,('resident PARITY not unique',len(candidates['PARITY']))
 vmm=candidates['VMM'][0];base=vmm['object1_base'];cells={}
 for name,off in contract['NMI_cells_object1'].items():
  size=2 if name=='saved_SS' else 4;raw,walk=reader.read(cr3,base+off,size)
  cells[name]={'linear':base+off,'bytes':raw.hex(),'value':int.from_bytes(raw,'little'),'walk':walk}
 head=cells['head']['value'];chain=[];seen=set();terminated=False
 for depth in range(8):
  assert head not in seen,'cyclic handler-chain snapshot';seen.add(head)
  if head==vmm['default_handler']:
   chain.append({'handler':head,'identity':'VMM native RET default'});terminated=True;break
  parity=next((p for p in candidates['PARITY'] if p['object1_base']+contract['PARITY_handler_offset']==head),None)
  if parity:
   cell=parity['object1_base']+contract['PARITY_predecessor_cell'];raw,walk=reader.read(cr3,cell,4)
   chain.append({'handler':head,'identity':'PARITY matching native prefix and live DDB',
    'predecessor_cell':cell,'predecessor':u32(raw),'walk':walk});head=u32(raw);continue
  try:raw,walk=reader.read(cr3,head,16);unknown={'bytes':raw.hex(),'walk':walk}
  except (AssertionError,ValueError) as ex:unknown={'read_error':str(ex)}
  chain.append({'handler':head,'identity':'unknown; no guessed chaining convention','evidence':unknown});break
 return {'contract_SHA256':hashlib.sha256((N/'Me11-live-NMI-byte-contract.json').read_bytes()).hexdigest(),
  'explicit_CR3':cr3,'VMM':vmm,'PARITY':candidates['PARITY'],'cells':cells,'immediate_chain':chain,
  'chain_reached_known_default_at_snapshot':terminated,'rejected':rejected,
  'snapshot_only_not_a_lifetime_or_NMI_writer_exclusion_certificate':True,
  'remaining':['changes after snapshot','private/dynamic hooks','deferred event callbacks and NMI return scheduling',
   'actual KS/NIC allocation aliases, IRQ/DMA writers, residency and recovery'],
  'NMI_injected_or_handler_written':False,'RAM_or_disk_written':False}
