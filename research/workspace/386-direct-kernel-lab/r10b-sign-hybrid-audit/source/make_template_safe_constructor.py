from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/win9x-r3-native-fastload.py').read_text(encoding='utf-8')
s=s.replace("r10b-sign-hybrid-audit/build-fastload-ne/native","r10b-sign-hybrid-audit/build-template-safe-ne/native")
s=s.replace('from ne_fastload import finalize as finalize_ne, audit as audit_ne','from ne_fastload import finalize as finalize_ne, audit as audit_ne\nfrom ne_template_checks import apply_data_read_veto')
needle="  code,rs=plan(buf,ss,targets,fixbyseg[j+1]);assert len(code)<65536,(row['name'],j,len(code))"
assert needle in s
s=s.replace(needle,needle+"\n  certificate_path=P/'r10b-sign-hybrid-audit/template-safe-modules'/row['system']/'read-certificate.json'\n  if row['name'].lower()=='dibeng.dll' and j==4:\n   certificate=json.loads(certificate_path.read_text(encoding='utf-8'));code,rs=apply_data_read_veto(code,buf,rs,certificate)\n  # Retain the expanded layout and retired auxiliary bytes; do not reuse them.\n",1)
s=s.replace("'BSWAPs',sum(s['BSWAPs']for g in segments for s in g['sites'])","'active BSWAP sites',sum(s['BSWAPs']for g in segments for s in g['sites']if s.get('active',True))")
(O/'source/win9x-r3-native-template-safe.py').write_text(s,encoding='utf-8')
print('Created template-aware NE constructor; expanded fastload layout retained',flush=True)
