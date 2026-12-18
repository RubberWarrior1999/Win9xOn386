"""Retain the complex native-fragment changing-stop negative permanently.
The short INC canary passed; do not generalize this interaction to all Unicorn.
"""
from pathlib import Path
import re,json,hashlib,datetime
N=Path(__file__).resolve().parents[1]
path=N/'source/prove_native_le_page_order.py';source=path.read_text()
assert source.count('u.ctl_remove_cache(0x100000,0x120000)')==4
negative=source.replace('u.ctl_remove_cache(0x100000,0x120000)','None')
negative=negative.replace("'LE-native-page-order-proof.json'","'LE-native-cache-negative-unexpected-pass.json'")
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'qualified_source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
 'negative_variant_normalized_text_sha256':hashlib.sha256(negative.encode()).hexdigest(),
 'only_change':'explicit translated-code cache removal disabled, same native bytes/data/stop schedule',
 'simple_INC_canary':'passed without flushing; failure is specific to this more complex changing-stop schedule',
 'Windows_or_ISO_written':False}
try:exec(compile(negative,'native-fixture-no-explicit-cache-flush','exec'),{'__name__':'retained_negative','__file__':str(path)})
except AssertionError as exc:result.update(negative_reproduced=True,assertion=str(exc),classification='instrument interaction, not Windows fault')
else:result.update(negative_reproduced=False,classification='inconclusive negative, do not assert universal cache defect')
(N/'LE-native-cache-regression.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
