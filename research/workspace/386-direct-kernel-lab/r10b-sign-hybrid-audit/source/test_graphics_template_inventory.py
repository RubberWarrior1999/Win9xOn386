import struct,json
from graphics_template_inventory import inspect_ranges,decode_graph,C,O
def check(b,kind='NE',mode=C.CS_MODE_16,base=0):
    a=dict(id=1,file=0,base=base,length=len(b),executable=True,mode=mode)
    return inspect_ranges(b,[a],{1:{base}},kind)[0]
tests=[]
f=check(bytes.fromhex('2ea11000c3')+bytes(40))
tests.append(('CS_relative_read_is_a_code_read',any(x['category']=='rooted_CS_relative_code_read' for x in f)))
f=check(bytes.fromhex('8d061000c3')+bytes(40))
tests.append(('LEA_is_not_a_memory_read',not any('code_read' in x['category'] for x in f)))
f=check(bytes.fromhex('f3a4c3')+bytes(40))
tests.append(('REP_copy_is_detected_but_not_certified',any(x['category']=='rooted_rep_copy_consumer' and not x['certified_generator'] for x in f)))
b=bytearray(b'\xc3'+bytes(96))
for i in range(8):struct.pack_into('<HH',b,9+4*i,70+i,1)
f=check(b)
tests.append(('unaligned_WORD_recipe_table_is_a_candidate_only',any(x['category']=='packed_recipe_table_candidate' and x['start']==9 and not x['certified_generator'] for x in f)))
f=check(bytes.fromhex('a110001000c3')+bytes(40),'PE',C.CS_MODE_32,0x100000)
tests.append(('PE_absolute_code_read_detected',any(x['category']=='rooted_absolute_code_read' and x['start']==0x100010 for x in f)))
f=check(bytes.fromhex('8d0510001000c3')+bytes(40),'PE',C.CS_MODE_32,0x100000)
tests.append(('PE_LEA_address_is_not_code_read',not any(x['category']=='rooted_absolute_code_read' for x in f)))
graph,scope=decode_graph(bytes.fromhex('ea10000000080090f3a4c3')+bytes(32),C.CS_MODE_32,0,[0])
tests.append(('far_selector_is_not_a_current_segment_code_offset',set(graph)=={0} and scope['unresolved_control_transfers']==1))
assert all(v for k,v in tests),tests
(O/'graphics-template-detector-regressions.json').write_text(json.dumps({'passed':True,'tests':[{'name':k,'passed':v} for k,v in tests]},indent=2),encoding='utf-8')
print('7 detector regressions passed',flush=True)
