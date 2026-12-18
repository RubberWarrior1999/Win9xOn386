"""Deterministic GDI loads with scalar ROP/fill oracles and explicit reporting."""
import struct
WIDTH=128;HEIGHT=64;PIXELS=WIDTH*HEIGHT
APIS=['IntersectClipRect','SelectClipRgn','CreateRectRgn','GetStockObject','SetBkMode','SetBkColor','SetTextColor']
USER_APIS=['CreateWindowExA','MoveWindow','RedrawWindow','DestroyWindow']
ROPS=[0xcc0020,0x660046,0x8800c6,0xee0086,0x330008,0xbb0226,0x550009]
def initialize(db,d):
    struct.pack_into('<IiiHHIIIIII',db,0x8000,40,WIDTH,-HEIGHT,1,32,0,PIXELS*4,0,0,0,0)
    for at,raw in [(0x8100,b'C:\\R10DEXT.BIN\0'),(0x8120,b'STATIC\0'),(0x8130,b'R10d\0'),(0x8150,b'DIBENG R10d clipping 123\0')]:db[at:at+len(raw)]=raw
    db[0xb000:0xb008]=b'R10DPX2\0';struct.pack_into('<I',db,0xb01c,44)
def variables(d):
    names=['sdc','tdc','sbm','tbm','sbits','tbits','old_sbm','old_tbm','w','h','rop','op','flip','kind','case','actual','expected','start_errors','count','region','window_a','window_b','screen_x','screen_y','clip','oracle','file','written','mismatch']
    return {name:d+0x8300+4*j for j,name in enumerate(names)}
def phase(phase,d,call,screen,rec):
    v=variables(d);out=['pushad']
    def setv(name,value):out.append(f'mov dword ptr [{v[name]}],{value}')
    if phase==9:
        out+=['call ex_setup','call ex_pixel_selftest']
        for k,w in enumerate([1,3,7,16,31,33,65]):
            for op,rop in enumerate(ROPS):
                for name,value in [('w',w),('h',17),('op',op),('rop',rop),('flip',(k+op)%4),('kind',0),('oracle',1),('case',k*7+op),('clip',0)]:setv(name,value)
                out+=['call ex_prepare','call ex_ref_rop','call ex_draw_rop','call ex_hash_compare','call ex_record']
        out +=[f'mov dword ptr [{rec+8}],49']
    elif phase==10:
        for k in range(6):
            for name,value in [('w',20+k*3),('h',12+k),('rop',[0x42,0xff0062,0x550009][k%3]),('op',k%3),('kind',1),('oracle',1),('case',k),('clip',1)]:setv(name,value)
            out+=['call ex_prepare','call ex_ref_fill','call ex_draw_fill','call ex_hash_compare','call ex_record']
        for k in range(3):
            for name,value in [('kind',2),('oracle',2),('case',k),('clip',k&1)]:setv(name,value)
            out+=['call ex_prepare','call ex_dual_text','call ex_hash_compare','call ex_record']
        out +=[f'mov dword ptr [{rec+8}],9']
    elif phase==11:
        out +=['mov ebx,16','ex_hide:','push 0',call('ShowCursor'),'dec ebx','jnz ex_hide']
        for k,(x,y) in enumerate([(246,101),(502,203),(118,306),(374,408)]):
            for j in range(4):
                for name,value in [('screen_x',x+j),('screen_y',y),('w',33),('h',4),('op',0),('rop',0xcc0020),('flip',0),('kind',3),('oracle',1),('case',k*4+j),('clip',0)]:setv(name,value)
                out+=['call ex_prepare','call ex_checker','call ex_ref_rop','call ex_screen_transfer','call ex_hash_compare','call ex_record']
        out +=['mov ebx,16','ex_show:','push 1',call('ShowCursor'),'dec ebx','jnz ex_show',f'mov dword ptr [{rec+8}],16']
    elif phase==12:
        out +=['call ex_windows_setup']
        for k,(x,y) in enumerate([(8,6),(20,10),(40,15),(3,3),(60,30),(90,45)]):
            for name,value in [('screen_x',x),('screen_y',y),('w',40),('h',24),('kind',4),('oracle',1),('case',k),('clip',0)]:setv(name,value)
            out+=['call ex_prepare','call ex_window_frame','call ex_hash_compare','call ex_record']
        out +=[f'push dword ptr [{v["window_b"]}]',call('DestroyWindow'),f'push dword ptr [{v["window_a"]}]',call('DestroyWindow'),'call ex_cleanup',f'mov dword ptr [{rec+8}],6']
    out+=['call ex_write_report','popad'];return out
def helpers(d,call,screen):
    v=variables(d);e=d+0x10000;out=[]
    def m(n):return f'dword ptr [{v[n]}]'
    def c(n,*args):return list(args)+[call(n)]
    def fail_if_zero(label):return ['test eax,eax',f'jnz {label}',f'inc dword ptr [{d+24}]',label+':']
    out+=['ex_setup:','pushad']
    for which in ['s','t']:
        out+=c('CreateCompatibleDC',f'push dword ptr [{screen}]')+[f'mov [{v[which+"dc"]}],eax']+fail_if_zero('ex_dc_'+which)
        out+=c('CreateDIBSection','push 0','push 0',f'push {v[which+"bits"]}','push 0',f'push {d+0x8000}',f'push {m(which+"dc")}')+[f'mov [{v[which+"bm"]}],eax']+fail_if_zero('ex_bmp_'+which)
        out+=c('SelectObject','push eax',f'push {m(which+"dc")}')+[f'mov [{v["old_"+which+"bm"]}],eax']
    out+=['popad','ret','ex_prepare:','pushad',call('GdiFlush'),'cld',f'mov eax,[{d+24}]',f'mov [{v["start_errors"]}],eax','xor ecx,ecx',f'mov edi,[{v["sbits"]}]','ex_source_fill:','mov eax,ecx','imul eax,eax,0x10203','xor eax,0x39a5c7','and eax,0xffffff','stosd','inc ecx',f'cmp ecx,{PIXELS}','jb ex_source_fill','xor ecx,ecx',f'mov edi,[{v["tbits"]}]','ex_target_fill:','mov eax,ecx','imul eax,eax,0x30201','xor eax,0x871234','and eax,0xffffff','stosd','inc ecx',f'cmp ecx,{PIXELS}','jb ex_target_fill',f'mov esi,[{v["tbits"]}]',f'mov edi,{e}',f'mov ecx,{PIXELS}','rep movsd']
    for dc in ['sdc','tdc']:out+=c('SelectClipRgn','push 0',f'push {m(dc)}')
    out +=['popad','ret','ex_ref_rop:','pushad','xor ebx,ebx','ex_rr_row:',f'mov eax,[{v["h"]}]','dec eax','sub eax,ebx',f'test {m("flip")},2','jnz ex_rr_y','mov eax,ebx','ex_rr_y:','add eax,2','shl eax,9',f'add eax,[{v["sbits"]}]',f'mov esi,eax',f'mov eax,[{v["w"]}]','dec eax',f'test {m("flip")},1','jnz ex_rr_x','xor eax,eax','ex_rr_x:','add eax,3','shl eax,2','add esi,eax','mov eax,ebx','add eax,3','shl eax,9',f'lea edi,[eax+{e+20}]',f'mov ecx,[{v["w"]}]','ex_rr_col:','mov eax,[esi]','mov edx,[edi]']
    for op in range(7):out +=[f'cmp {m("op")},{op}',f'je ex_rr_op{op}']
    for op,ops in enumerate([[],['xor eax,edx'],['and eax,edx'],['or eax,edx'],['not eax'],['not eax','or eax,edx'],['mov eax,edx','not eax']]):out +=[f'ex_rr_op{op}:']+ops+['jmp ex_rr_store']
    out+=['ex_rr_store:','and eax,0xffffff','mov [edi],eax','add edi,4',f'test {m("flip")},1','jz ex_rr_forward','sub esi,4','jmp ex_rr_next','ex_rr_forward:','add esi,4','ex_rr_next:','dec ecx','jnz ex_rr_col','inc ebx',f'cmp ebx,[{v["h"]}]','jb ex_rr_row','popad','ret']
    out+=['ex_draw_rop:','pushad',f'cmp {m("flip")},0','jne ex_stretch']
    out+=c('BitBlt',f'push {m("rop")}','push 2','push 3',f'push {m("sdc")}',f'push {m("h")}',f'push {m("w")}','push 3','push 5',f'push {m("tdc")}')+['jmp ex_draw_done','ex_stretch:']
    out +=[f'mov eax,[{v["w"]}]','mov ecx,3',f'test {m("flip")},1','jz ex_sw','add ecx,eax','dec ecx','neg eax','ex_sw:',f'mov edx,[{v["h"]}]','mov ebx,2',f'test {m("flip")},2','jz ex_sh','add ebx,edx','dec ebx','neg edx','ex_sh:']
    out+=c('StretchBlt',f'push {m("rop")}','push edx','push eax','push ebx','push ecx',f'push {m("sdc")}',f'push {m("h")}',f'push {m("w")}','push 3','push 5',f'push {m("tdc")}')
    out+=['ex_draw_done:']+fail_if_zero('ex_draw_ok')+[call('GdiFlush'),'popad','ret']
    out+=['ex_ref_fill:','pushad','xor ebx,ebx',f'mov edi,{e}','ex_rf_row:','xor ecx,ecx','ex_rf_col:','cmp ecx,8','jb ex_rf_skip','cmp ecx,38','jae ex_rf_skip','cmp ebx,5','jb ex_rf_skip','cmp ebx,21','jae ex_rf_skip','cmp ecx,5','jb ex_rf_skip',f'mov eax,[{v["w"]}]','add eax,5','cmp ecx,eax','jae ex_rf_skip','cmp ebx,3','jb ex_rf_skip',f'mov eax,[{v["h"]}]','add eax,3','cmp ebx,eax','jae ex_rf_skip',f'cmp {m("op")},0','jne ex_rf_notblack','mov dword ptr [edi],0','jmp ex_rf_skip','ex_rf_notblack:',f'cmp {m("op")},1','jne ex_rf_invert','mov dword ptr [edi],0xffffff','jmp ex_rf_skip','ex_rf_invert:','xor dword ptr [edi],0xffffff','ex_rf_skip:','add edi,4','inc ecx',f'cmp ecx,{WIDTH}','jb ex_rf_col','inc ebx',f'cmp ebx,{HEIGHT}','jb ex_rf_row','popad','ret','ex_draw_fill:','pushad']
    out+=c('IntersectClipRect','push 21','push 38','push 5','push 8',f'push {m("tdc")}')
    out+=c('PatBlt',f'push {m("rop")}',f'push {m("h")}',f'push {m("w")}','push 3','push 5',f'push {m("tdc")}')+fail_if_zero('ex_fill_ok')+[call('GdiFlush'),'popad','ret']
    out +=['ex_dual_text:','pushad',call('GdiFlush'),f'mov esi,[{v["tbits"]}]',f'mov edi,[{v["sbits"]}]',f'mov ecx,{PIXELS}','cld','rep movsd']
    for dc in ['sdc','tdc']:
        out+=c('GetStockObject','push 16')+['push eax',f'push {m(dc)}',call('SelectObject')]
        out+=c('SetBkMode','push 2',f'push {m(dc)}')+c('SetBkColor','push 0xffffff',f'push {m(dc)}')+c('SetTextColor','push 0',f'push {m(dc)}')
        out +=[f'cmp {m("clip")},0',f'je ex_txt_noclip_{dc}']+c('IntersectClipRect','push 25','push 100','push 8','push 12',f'push {m(dc)}')+[f'ex_txt_noclip_{dc}:']
        out+=c('TextOutA','push 23',f'push {d+0x8150}','push 9','push 7',f'push {m(dc)}')+fail_if_zero('ex_text_'+dc)
    out +=[call('GdiFlush'),f'mov esi,[{v["sbits"]}]',f'mov edi,{e}',f'mov ecx,{PIXELS}','cld','rep movsd','popad','ret']
    out+=['ex_checker:','pushad',call('GdiFlush'),'xor ebx,ebx',f'mov edi,[{v["sbits"]}]','ex_ck_row:','xor ecx,ecx','ex_ck_col:','mov eax,ecx','xor eax,ebx','and eax,1','neg eax','and eax,0xffffff','stosd','inc ecx',f'cmp ecx,{WIDTH}','jb ex_ck_col','inc ebx',f'cmp ebx,{HEIGHT}','jb ex_ck_row','popad','ret']
    out+=['ex_screen_transfer:','pushad']
    out+=c('BitBlt','push 0xcc0020','push 2','push 3',f'push {m("sdc")}',f'push {m("h")}',f'push {m("w")}',f'push {m("screen_y")}',f'push {m("screen_x")}',f'push dword ptr [{screen}]')+fail_if_zero('ex_screen_put')
    out+=c('BitBlt','push 0xcc0020',f'push {m("screen_y")}',f'push {m("screen_x")}',f'push dword ptr [{screen}]',f'push {m("h")}',f'push {m("w")}','push 3','push 5',f'push {m("tdc")}')+fail_if_zero('ex_screen_get')+[call('GdiFlush'),'popad','ret']
    out+=['ex_windows_setup:','pushad']
    for name,x,y,w,h,style in [('window_a',180,160,128,64,0x90000004),('window_b',188,166,40,24,0x90000006)]:
        out+=c('CreateWindowExA','push 0','push 0','push 0','push 0',f'push {h}',f'push {w}',f'push {y}',f'push {x}',f'push {style}',f'push {d+0x8130}',f'push {d+0x8120}','push 8')+[f'mov [{v[name]}],eax']+fail_if_zero('ex_'+name+'_ok')
    out+=['popad','ret','ex_window_frame:','pushad']
    out+=['push 1','push 24','push 40',f'mov eax,[{v["screen_y"]}]','add eax,160','push eax',f'mov eax,[{v["screen_x"]}]','add eax,180','push eax',f'push {m("window_b")}',call('MoveWindow')]+fail_if_zero('ex_window_move')
    for hwnd in ['window_a','window_b']:out+=c('RedrawWindow','push 0x185','push 0','push 0',f'push {m(hwnd)}')+fail_if_zero('ex_redraw_'+hwnd)
    out +=['push 50',call('Sleep')]+c('BitBlt','push 0xcc0020','push 160','push 180',f'push dword ptr [{screen}]','push 64','push 128','push 0','push 0',f'push {m("tdc")}')+fail_if_zero('ex_window_capture')+[call('GdiFlush')]
    out +=[f'mov edi,{e}','xor ebx,ebx','ex_win_ref_row:','xor ecx,ecx','ex_win_ref_col:','xor eax,eax',f'cmp ecx,[{v["screen_x"]}]','jb ex_win_pixel',f'mov edx,[{v["screen_x"]}]','add edx,40','cmp ecx,edx','jae ex_win_pixel',f'cmp ebx,[{v["screen_y"]}]','jb ex_win_pixel',f'mov edx,[{v["screen_y"]}]','add edx,24','cmp ebx,edx','jae ex_win_pixel','mov eax,0xffffff','ex_win_pixel:','stosd','inc ecx','cmp ecx,128','jb ex_win_ref_col','inc ebx','cmp ebx,64','jb ex_win_ref_row','popad','ret']
    out+=['ex_hash_compare:','pushad',call('GdiFlush'),f'mov esi,[{v["tbits"]}]','call ex_hash',f'mov [{v["actual"]}],eax',f'mov esi,{e}','call ex_hash',f'mov [{v["expected"]}],eax',f'mov esi,[{v["tbits"]}]',f'mov edi,{e}','call ex_pixel_compare',f'mov [{v["mismatch"]}],ebx',f'mov eax,[{v["expected"]}]',f'cmp eax,[{v["actual"]}]','je ex_hash_ok',f'inc dword ptr [{d+24}]','ex_hash_ok:','popad','ret','ex_hash:','mov eax,0x811c9dc5',f'mov ecx,{PIXELS}','ex_hash_loop:','mov edx,[esi]','and edx,0xffffff','xor eax,edx','imul eax,eax,16777619','add esi,4','dec ecx','jnz ex_hash_loop','ret','ex_record:','pushad',f'mov eax,[{v["count"]}]','imul eax,eax,44',f'lea edi,[eax+{d+0xb040}]']
    for k,n in enumerate(['phase','case','kind','w','h','rop','actual','expected','errors','oracle','mismatch']):
        if n=='phase':out +=[f'mov eax,[{d+12}]']
        elif n=='errors':out +=[f'mov eax,[{d+24}]',f'sub eax,[{v["start_errors"]}]']
        else:out +=[f'mov eax,[{v[n]}]']
        out +=[f'mov [edi+{k*4}],eax']
    out +=[f'inc {m("count")}',f'mov eax,[{v["count"]}]',f'mov [{d+0xb018}],eax','popad','ret','ex_write_report:','pushad','cld',f'mov esi,{d+0x3c0}',f'mov edi,{d+0xb008}','mov ecx,16','rep movsb']
    out+=c('CreateFileA','push 0','push 0x80','push 2','push 0','push 3','push 0x40000000',f'push {d+0x8100}')+[f'mov [{v["file"]}],eax','cmp eax,-1','jne ex_report_open',f'inc dword ptr [{d+24}]','jmp ex_report_end','ex_report_open:',f'mov eax,[{v["count"]}]','imul eax,eax,44','add eax,64']
    out+=c('WriteFile','push 0',f'push {v["written"]}','push eax',f'push {d+0xb000}',f'push {m("file")}')+fail_if_zero('ex_report_write')+c('FlushFileBuffers',f'push {m("file")}')+c('CloseHandle',f'push {m("file")}')+['ex_report_end:','popad','ret','ex_cleanup:','pushad']
    for key,api in [('sdc','DeleteDC'),('tdc','DeleteDC'),('sbm','DeleteObject'),('tbm','DeleteObject')]:out+=c(api,f'push {m(key)}')
    out+=['popad','ret']
    out+=['ex_pixel_compare:','xor ebx,ebx',f'mov ecx,{PIXELS}','ex_pixel_loop:','mov eax,[esi]','xor eax,[edi]','and eax,0xffffff','jz ex_pixel_equal','inc ebx','ex_pixel_equal:','add esi,4','add edi,4','dec ecx','jnz ex_pixel_loop','ret','ex_pixel_selftest:','pushad','call ex_prepare']
    for index,mutation,expected in [(0,None,0),(1,1,1),(2,1,0),(3,0xff000000,0)]:
        if mutation is not None:out +=[f'mov esi,[{v["tbits"]}]',f'xor dword ptr [esi],{mutation}']
        out +=[f'mov esi,[{v["tbits"]}]',f'mov edi,{e}','call ex_pixel_compare',f'mov [{d+0xb020+index*4}],ebx',f'cmp ebx,{expected}','jne ex_pixel_selftest_bad']
    out +=[f'mov esi,[{v["tbits"]}]','xor dword ptr [esi],0xff000000',f'mov dword ptr [{d+0xb030}],{PIXELS}',f'mov dword ptr [{d+0xb034}],0xffffff',f'mov dword ptr [{d+0xb038}],1','popad','ret','ex_pixel_selftest_bad:',f'inc dword ptr [{d+24}]',f'mov dword ptr [{d+0xb038}],2','popad','ret']
    return ['rep movsd dword ptr es:[edi], dword ptr [esi]' if x=='rep movsd' else x for x in out]
