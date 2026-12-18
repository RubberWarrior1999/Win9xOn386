"""Read GetWinFlags' resident word from emulator RAM snapshots; no writes."""
from pathlib import Path
import struct,re,json,array,sys
root=Path(__file__).resolve().parent
snaproot=root.parent/'winme-386-audit/reports/install-386-v2/boot-failure'
pattern=bytes.fromhex('1e2e8e1e0200a1cc138b16ce131fcb')
results=[]
inputs=[('me',Path(sys.argv[1]))] if len(sys.argv)>1 else [('me',snaproot/'cpu-identity-live70'),('98fe',snaproot/'cpu-identity-98fe-live70')]
for label,folder in inputs:
    ram=(folder/'ram.bin').read_bytes()
    words=array.array('I');words.frombytes(ram)
    def read(pd,va,n):
        out=b''
        while n:
            de=words[(pd+(va>>22)*4)//4]
            if not de&1 or de&~4095>=len(ram):return out
            te=words[((de&~4095)+((va>>12)&1023)*4)//4]
            if not te&1 or te&~4095>=len(ram):return out
            p=(te&~4095)+(va&4095);take=min(n,4096-(va&4095))
            out+=ram[p:p+take];va+=take;n-=take
        return out
    for match in sorted(re.finditer(re.escape(pattern),ram),key=lambda m:m.start(),reverse=True):
        if any(r['system']==label for r in results):break
        physical=match.start();start=physical-0x552
        ds=struct.unpack_from('<H',ram,start+2)[0]
        # Exclude unrelocated file-cache copies (e.g. selector FFFF).
        if ds==0xffff or ds&7!=7:continue
        refs=[idx*4 for idx,v in enumerate(words) if v&1 and v&~4095==physical&~4095]
        aliases=[]
        for ref in refs:
            pt=ref&~4095;ti=(ref&4095)//4
            for idx,v in enumerate(words):
                if v&1 and v&~4095==pt:
                    pde=idx*4;pd=pde&~4095
                    va=((pde&4095)//4<<22)+(ti<<12)+(physical&4095)-0x552
                    # These KRNL386 shared code segments reside in Win9x's
                    # 0x80000000 shared arena. Low DOS/file-cache aliases are
                    # not the resident Win16 kernel and can match zero data.
                    if 0x80000000<=va<0x81000000:aliases.append((pd,va))
        for pd,base in aliases:
            pat=struct.pack('<H',base&65535)+bytes([(base>>16)&255]);at=0
            while True:
                at=ram.find(pat,at)
                if at<0:break
                desc=at-2;at+=1
                if desc<0 or desc+16>len(ram):continue
                code=ram[desc:desc+8]
                if code[7]!=base>>24 or code[5]&0xf8!=0xf8:continue
                # Code segment 3 immediately precedes automatic data segment 4.
                d=ram[desc+8:desc+16]
                if d[5]&0xf8!=0xf0:continue
                database=d[2]+(d[3]<<8)+(d[4]<<16)+(d[7]<<24)
                flags=read(pd,database+0x13cc,4)
                if len(flags)!=4:continue
                winflags=int.from_bytes(flags,'little')
                if not winflags&0x20:continue
                result={'system':label,'code_physical':hex(physical),'page_directory':hex(pd),'code_base':hex(base),'data_selector':hex(ds),'inferred_ldt_physical':hex(desc-((ds-8)&~7)),'data_descriptor':d.hex(),'data_base':hex(database),'winflags':hex(winflags),'cpu386':bool(winflags&4),'cpu486':bool(winflags&8),'cpuid_flag':bool(winflags&0x2000)}
                results.append(result)
    print(label,json.dumps([r for r in results if r['system']==label]))
dest=Path(sys.argv[2]) if len(sys.argv)>2 else root/'live-winflags.json'
dest.write_text(json.dumps(results,indent=2))
