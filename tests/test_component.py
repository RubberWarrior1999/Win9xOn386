from pathlib import Path
import hashlib,importlib.util,json,tempfile,unittest,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('patcher',ROOT/'tools/apply_component.py');patcher=importlib.util.module_from_spec(s);s.loader.exec_module(patcher)
class ComponentTests(unittest.TestCase):
 def setUp(self):
  self.old=b'0123456789';self.new=b'01abc789';self.r=dict(schema=1,id='synthetic',input_bytes=10,input_sha256=patcher.sha(self.old),output_bytes=8,output_sha256=patcher.sha(self.new),operations=[dict(copy=[0,2]),dict(data='616263'),dict(copy=[7,3])])
 def test_roundtrip(self):self.assertEqual(patcher.apply(self.old,self.r),self.new)
 def test_wrong_original(self):
  with self.assertRaises(ValueError):patcher.apply(b'bad',self.r)
 def test_corrupt_result(self):
  self.r['output_sha256']='0'*64
  with self.assertRaises(ValueError):patcher.apply(self.old,self.r)
 def test_bad_copy(self):
  self.r['operations']=[dict(copy=[9,2])]
  with self.assertRaises(ValueError):patcher.apply(self.old,self.r)
 def test_oversize(self):
  self.r['output_bytes']=1
  with self.assertRaises(ValueError):patcher.apply(self.old,self.r)
 def test_cli_no_overwrite(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t);(d/'old').write_bytes(self.old);(d/'recipe.json').write_text(json.dumps(self.r));(d/'out').write_bytes(b'keep')
   r=subprocess.run([sys.executable,str(ROOT/'tools/apply_component.py'),str(d/'recipe.json'),str(d/'old'),'--output',str(d/'out')],capture_output=True)
   self.assertNotEqual(r.returncode,0);self.assertEqual((d/'out').read_bytes(),b'keep')
if __name__=='__main__':unittest.main()
