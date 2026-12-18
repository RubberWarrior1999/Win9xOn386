from pathlib import Path
import json,re,unittest
ROOT=Path(__file__).resolve().parents[1]
class RecipeTests(unittest.TestCase):
 def test_index_and_bounds(self):
  index=json.loads((ROOT/'patches/r6e/index.json').read_text())
  self.assertEqual({r['system'] for r in index['recipes']},{'98fe','98se','me'})
  self.assertEqual(len({r['id'] for r in index['recipes']}),len(index['recipes']))
  for entry in index['recipes']:
   with self.subTest(recipe=entry['id']):
    r=json.loads((ROOT/entry['recipe']).read_text());self.assertEqual(r['id'],entry['id']);self.assertEqual(r['schema'],1)
    for key in ['input_sha256','output_sha256']:self.assertRegex(r[key],r'^[0-9a-f]{64}$');self.assertEqual(r[key],entry[key])
    size=0
    for op in r['operations']:
     if set(op)=={'copy'}:
      at,n=op['copy'];self.assertGreaterEqual(at,0);self.assertGreater(n,0);self.assertLessEqual(at+n,r['input_bytes']);size+=n
     else:self.assertEqual(set(op),{'data'});size+=len(bytes.fromhex(op['data']))
    self.assertEqual(size,r['output_bytes'])
if __name__=='__main__':unittest.main()
