from pathlib import Path
import json
TMP=Path(r'C:\Users\user\AppData\Local\Temp');source=TMP/'win9x-r5-tests.py'
ns={'__file__':str(source)};exec(source.read_text().split('results=[];examples=[]')[0],ns);globals().update(ns)
rows=[];examples=[];profile=('386',False,False,0)
for site in record['sites']:
 if site['kind']=='conditional-API':continue
 count=0
 for base in [0x10000,0x1000000]:
  a,b=TestCPU(record['source'],base,False),TestCPU(record['output'],base,True)
  for expected in edges:
   desired=NODE if site['kind']=='publication'else(expected+1)&0xffffffff
   for current in [expected,0,desired,(expected+7)&0xffffffff,(expected-1)&0xffffffff]:
    for flags in [2,0xcd7]:
     x=run(a,site,expected,0,flags,profile,initial_head=current,counter_fragment=True)
     y=run(b,site,expected,0,flags,profile,initial_head=current,counter_fragment=True)
     assert x==y,(site['kind'],base,expected,current,flags,x,y)
     count+=1
     if base==0x10000 and expected==1 and flags==2 and current in [0,desired]:
      examples.append({'kind':site['kind'],'expected':expected,'actual_head':current,'IF':0,'original_R5_equal':True,'GPR':x[0],'head_after':int.from_bytes(x[2][:4],'little'),'node_next_after':int.from_bytes(x[3][:4],'little'),'saved_local':x[-1].hex()})
 rows.append({'kind':site['kind'],'comparisons':count,'scope':'Original and R5 fragments through common continuation, with expected context and current head independently supplied and IF already clear. This explicitly tests fast-path conditional branches, including stale inputs; it is not a claim that every supplied fragment state is naturally reached by the full function.'})
 print(site['kind'],'frozen IF0 cases',count,'passed',flush=True)
out={'additional_actual_fragment_comparisons':sum(x['comparisons']for x in rows),'sites':rows,'examples':examples,'profiles':['386'],'image_bases':['0x10000','0x1000000'],'incoming_IF':False,'failures':[]}
(O/'frozen-state-tests.json').write_text(json.dumps(out,indent=2));print('FROZEN TOTAL',out['additional_actual_fragment_comparisons'],flush=True)

