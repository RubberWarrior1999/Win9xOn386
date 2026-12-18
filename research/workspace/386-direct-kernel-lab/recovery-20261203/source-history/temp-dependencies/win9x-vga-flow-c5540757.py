from pathlib import Path
TMP=Path(r'C:\Users\user\AppData\Local\Temp')
s=(TMP/'win9x-indirect-ne.py').read_text()
s=s.replace("O=P/'indirect-review'","O=P/'r5/vga-review'")
s=s.replace(";out=[]",";raw=[r for r in raw if r['file'].lower()=='vga.drv'];out=[]",1)
insert=" import pickle\n with (O/(row['system']+'-'+row['sha256'][:16]+'.pickle')).open('wb')as stream:pickle.dump({'seen':seen,'tiers':tiers,'parents':parents,'segments':segments,'fix':fix,'entries':entries,'tables':tables},stream,protocol=4)\n"
s=s.replace(" if len(out)%10==0:",insert+" if len(out)%10==0:")
exec(compile(s,str(TMP/'win9x-indirect-ne.py'),'exec'),globals())

