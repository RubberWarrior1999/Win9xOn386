from pathlib import Path
import hashlib,json,tempfile,unittest
from win9x.automatic import detect_profile,plan_paths

class AutomaticTests(unittest.TestCase):
    def fixture(self,root):
        (root/'profiles').mkdir()
        for key,data in [('98fe',b'first'),('98se',b'second'),('me',b'millennium')]:
            (root/(key+'.iso')).write_bytes(data)
            (root/'profiles'/(key+'.json')).write_text(json.dumps(dict(source=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))))
    def test_all_profiles_identified_by_contents_not_filename(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);self.fixture(root)
            for key in ('98fe','98se','me'):
                source=root/'renamed.iso';source.write_bytes((root/(key+'.iso')).read_bytes());self.assertEqual(detect_profile(root,source),key)
    def test_wrong_hash_same_size_rejected_without_writes(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);self.fixture(root);source=root/'bad.iso';source.write_bytes(b'wrong');before=set(root.iterdir())
            with self.assertRaises(ValueError):detect_profile(root,source)
            self.assertEqual(set(root.iterdir()),before)
    def test_new_paths_skip_outputs_and_sidecars_and_workspaces(self):
        with tempfile.TemporaryDirectory() as t:
            source=Path(t)/'source.iso';source.write_bytes(b'original');work,out=plan_paths(source)
            # Windows CI may expose TEMP through RUNNER~1 while resolve()
            # returns runneradmin. Compare directory identity, not spelling.
            self.assertTrue(out.parent.samefile(source.parent));self.assertNotEqual(out,source);self.assertFalse(work.exists());self.assertFalse(out.exists())
            out.with_suffix('.iso.build.json').write_text('evidence');other_work,other_out=plan_paths(source)
            self.assertNotEqual(other_out,out);other_work.mkdir();self.assertNotEqual(plan_paths(source)[1],other_out)
            self.assertEqual(source.read_bytes(),b'original')
    def test_ambiguous_profiles_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);self.fixture(root);(root/'profiles/me.json').write_bytes((root/'profiles/98fe.json').read_bytes())
            with self.assertRaises(ValueError):detect_profile(root,root/'98fe.iso')

if __name__=='__main__':unittest.main(verbosity=2)
