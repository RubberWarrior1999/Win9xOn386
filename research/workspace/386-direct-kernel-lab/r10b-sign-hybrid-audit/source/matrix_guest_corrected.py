import matrix_guest_progress as previous
initialize=previous.initialize
FORMATS=previous.FORMATS
def code(d,call,hdc,rec4):
    seq=previous.code(d,call,hdc,rec4)
    # Source pixels of a negative32 extent start at31, not at32. Both
    # positive destination extents remain32. Stack order is unchanged.
    marker=['push 0xcc0020','push -32','push -32','push 32','push 32']
    hits=0
    for i in range(len(seq)-len(marker)+1):
        if seq[i:i+len(marker)]==marker:
            seq[i+3:i+5]=['push 31','push 31'];hits+=1
    assert hits==1
    # Synchronize prior GDI work before directly writing newly selected bits.
    for label in ['mx_src_selected:','mx_dst_selected:']:
        i=seq.index(label);seq.insert(i+1,call('GdiFlush'))
    return seq
