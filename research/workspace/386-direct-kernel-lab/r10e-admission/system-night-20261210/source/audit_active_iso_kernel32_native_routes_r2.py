"""Preserve failed all-systems-JMP assumption; classify stock/native media honestly."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/audit_active_iso_kernel32_native_routes.py').read_text()
s=s.replace("assert not dest.exists();dest.mkdir(parents=True)","dest.mkdir(parents=True,exist_ok=True)")
a="fdi=extract(cabdir/cab,dest,['kernel32.dll']);assert fdi['Microsoft_FDICopy_success'] and not fdi['callback_errors'] and len(fdi['extracted'])==1"
b="""fdi=extract(cabdir/cab,dest,['kernel32.dll']);assert fdi['Microsoft_FDICopy_success'] and not fdi['callback_errors'] and len(fdi['extracted'])==1
 (dest/'FDI-extraction.json').write_text(json.dumps(fdi,indent=2))"""
assert s.count(a)==1;s=s.replace(a,b)
s=s.replace("  assert before==bytes([0xeb,(ptr['initial_slow_RVA']-a-2)&255])","  is_jump=before==bytes([0xeb,(ptr['initial_slow_RVA']-a-2)&255])")
s=s.replace("'current':before.hex(),'stock_restoration':after.hex()","'current':before.hex(),'stock_bytes':after.hex(),'already_stock':before==after,'short_JMP_to_slow':is_jump")
s=s.replace(" assert sorted(diffs)==sorted(expected_diffs) and len(diffs)==8"," classification='exact_stock' if data==stock else 'exact_four_short_JMPs' if sorted(diffs)==sorted(expected_diffs) and all(x['short_JMP_to_slow'] for x in planned) else 'other_changes_need_independent_review'")
s=s.replace(" for pos in diffs:restoration[pos]=stock[pos]"," for pos in expected_diffs:restoration[pos]=stock[pos]")
s=s.replace(" assert bytes(restoration)==stock"," restored_is_stock=bytes(restoration)==stock")
s=s.replace("needle=struct.pack('<I',ptr['native_VA']);a=stock.find(needle)","needle=struct.pack('<I',ptr['native_VA']);a=data.find(needle)")
s=s.replace("a=stock.find(needle,a+1)","a=data.find(needle,a+1)")
s=s.replace(" for sec in pe.sections:"," for sec in patched.sections:")
s=s.replace("'whole_DLL_diff_bytes':8","'whole_DLL_diff_bytes':len(diffs),'classification':classification")
s=s.replace("'restoration_plan_only':planned,'in_RAM_restoration_equals_entire_stock_DLL':True","'native_entry_reviews':planned,'restoration_plan_only':planned if classification=='exact_four_short_JMPs' else [],'in_RAM_native_prefix_restoration_equals_entire_stock_DLL':restored_is_stock")
s=s.replace("'stock_identity_after_in_RAM_restoration':True","'classification':x['classification']")
s=s.replace("'KERNEL32-native-route-restoration-review.json'","'KERNEL32-native-route-restoration-review-r2.json'")
s=s.replace("'proposal':'Consider removing obsolete unconditional fast-entry JMPs rather than adding a new initializer, only after current CPU386 dispatch and complete valid-entry/slot contracts are demonstrated.'","'proposal':'Classify each actual ISO independently. Keep stock KERNEL32 unchanged. Only media with explicit four short JMPs may have a restoration candidate; installed Me11 is a separate identity. Fresh runtime evidence remains mandatory.'")
exec(compile(s,'three-ISO-KERNEL32-stock-or-JMP-classification','exec'),{'__file__':str(__file__),'__name__':'K32_native_review_r2'})
