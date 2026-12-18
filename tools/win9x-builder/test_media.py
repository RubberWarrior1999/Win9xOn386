from pathlib import Path
import hashlib,io,struct,tempfile,unittest
from win9x import media

def synthetic_iso(root):
    import pycdlib
    boot=root/'floppy.img';raw=bytearray(1474560);raw[510:512]=b'\x55\xaa';boot.write_bytes(raw)
    payload=root/'payload';payload.write_bytes(b'original payload\0'*17)
    source=root/'source.iso';c=pycdlib.PyCdlib();c.new(interchange_level=3,joliet=3,vol_ident='SOURCE')
    c.add_directory(iso_path='/WIN98',joliet_path='/win98');c.add_directory(iso_path='/SHORT',joliet_path='/A long name');c.add_directory(iso_path='/EMPTY',joliet_path='/Empty folder')
    c.add_file(str(payload),iso_path='/WIN98/W98SETUP.BIN;1',joliet_path='/win98/w98setup.bin');c.add_file(str(payload),iso_path='/SHORT/FILE.TXT;1',joliet_path='/A long name/File title.txt')
    c.add_file(str(boot),iso_path='/START.IMG;1',joliet_path='/start.img');c.add_eltorito('/START.IMG;1',bootcatfile='/SOURCE.CAT;1',joliet_bootcatfile='/source.cat',media_name='floppy',boot_load_size=2880,boot_load_seg=0)
    c.write(str(source));c.close()
    return source,dict(cabinet_directory='WIN98',boot=dict(media=2,bytes=1474560,sha256=hashlib.sha256(raw).hexdigest(),load_segment=0,load_sectors=1))

class MediaTests(unittest.TestCase):
    def test_namespaces_payloads_and_floppy_boot(self):
        import pycdlib
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);source,profile=synthetic_iso(root);work=root/'work';work.mkdir();before=hashlib.sha256(source.read_bytes()).hexdigest()
            extracted=root/'recovered.img';self.assertEqual(media.extract_startup(source,extracted,profile['boot'])['sha256'],profile['boot']['sha256'])
            with self.assertRaises(ValueError):media.extract_startup(source,extracted,profile['boot'])
            wrong=dict(profile['boot'],sha256='0'*64)
            with self.assertRaises(ValueError):media.extract_startup(source,root/'wrong.img',wrong)
            self.assertFalse((root/'wrong.img').exists())
            m=media.snapshot(source,work,profile,log=lambda x:None);changed=work/'setup.bin';changed.write_bytes(b'new setup');path=next(x['iso_path'] for x in m['files'] if x['logical']=='WIN98/W98SETUP.BIN')
            output=root/'current.iso';result=media.master(m,{path:changed},work,output,'WIN9X386',968889600,log=lambda x:None)
            self.assertTrue(result['all_payload_hashes_verified']);self.assertTrue(result['startup_image_exact']);self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),before)
            c=pycdlib.PyCdlib();c.open(str(output))
            try:
                f=io.BytesIO();c.get_file_from_iso_fp(f,joliet_path='/win98/w98setup.bin');self.assertEqual(f.getvalue(),b'new setup')
                f=io.BytesIO();c.get_file_from_iso_fp(f,joliet_path='/A long name/File title.txt');self.assertEqual(f.getvalue(),(root/'payload').read_bytes())
                self.assertTrue(c.get_record(iso_path='/EMPTY').is_dir());self.assertTrue(c.get_record(joliet_path='/Empty folder').is_dir())
            finally:c.close()
    def test_slice_boundaries_and_shared_positions(self):
        import threading
        source=io.BytesIO(b'0123456789');lock=threading.RLock();a=media.Slice(source,1,3,lock);b=media.Slice(source,5,4,lock)
        self.assertEqual(a.read(1),b'1');self.assertEqual(b.read(2),b'56');self.assertEqual(a.read(),b'23');self.assertEqual(b.read(),b'78')
        with self.assertRaises(ValueError):a.seek(4)
    def test_large_replacement_budget_stops_before_writing(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);source,profile=synthetic_iso(root);work=root/'work';work.mkdir();manifest=media.snapshot(source,work,profile,log=lambda x:None)
            replacement=work/'large.bin'
            with replacement.open('xb') as f:f.truncate(20*1024*1024)
            path=next(row['iso_path'] for row in manifest['files'] if row['logical']=='WIN98/W98SETUP.BIN');output=root/'over-budget.iso'
            def budget(extra):
                if extra>10*1024*1024:raise ValueError('Synthetic resource limit')
            with self.assertRaisesRegex(ValueError,'Synthetic resource limit'):media.master(manifest,{path:replacement},work,output,'WIN9X386',968889600,log=lambda x:None,budget=budget)
            self.assertFalse(output.exists());self.assertFalse(output.with_suffix('.iso.partial').exists())

if __name__=='__main__':unittest.main(verbosity=2)
