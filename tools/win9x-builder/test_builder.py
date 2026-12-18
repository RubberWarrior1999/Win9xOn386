from pathlib import Path
import hashlib,json,sys,tempfile,unittest
from test_cabinet import make_cab
from win9x import cabbuild,media

def rule(original,current,ident,name):
    return dict(schema=1,id=ident,system='98fe',module=name,input_bytes=len(original),output_bytes=len(current),input_sha256=hashlib.sha256(original).hexdigest(),output_sha256=hashlib.sha256(current).hexdigest(),operations=[dict(data=current.hex())])

@unittest.skipUnless(sys.platform=='win32','Native Windows FDI pipeline')
class BuildTests(unittest.TestCase):
    def test_whole_folder_patch_and_unmodified_member(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);source=root/'original';source.mkdir();before=b'original'*5000;after=b'current'*6000;untouched=b'unchanged'*1000
            (source/'ONE.CAB').write_bytes(make_cab([('ONE.BIN',before),('TWO.BIN',untouched)]));r=rule(before,after,'test-one','one.bin')
            outputs,summary=cabbuild.build(source,{'one.bin':r},root/'work',log=lambda x:None)
            self.assertEqual(summary['matched_components'],1);self.assertEqual(summary['verified_folder_members'],2);self.assertTrue(summary['all_affected_members_exact']);self.assertTrue(outputs['ONE.CAB'].exists())
    def test_opaque_catalog_requires_exact_identity(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);source=root/'source';source.mkdir();data=b'not an MSCF cabinet';(source/'CATALOG.CAB').write_bytes(data)
            pinned={'CATALOG.CAB':dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())}
            outputs,summary=cabbuild.build(source,{},root/'good',log=lambda x:None,opaque=pinned)
            self.assertEqual(outputs,{});self.assertEqual(summary['matched_components'],0)
            (source/'CATALOG.CAB').write_bytes(data+b'changed')
            with self.assertRaises(ValueError):cabbuild.build(source,{},root/'bad',log=lambda x:None,opaque=pinned)
    def test_original_iso_to_checked_current_iso(self):
        import pycdlib
        from win9x.engine import Builder,resume_master
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);app=root/'app';(app/'profiles').mkdir(parents=True);(app/'patches').mkdir();payload=root/'payload.cab';a=b'original'*3000;b=b'current'*4000;payload.write_bytes(make_cab([('ONE.BIN',a),('TWO.BIN',b'keep')]))
            setup=root/'setup';setup.write_bytes(b'original installer');boot=root/'boot';boot_data=bytearray(1474560);boot_data[510:512]=b'\x55\xaa';boot.write_bytes(boot_data)
            source=root/'source.iso';iso=pycdlib.PyCdlib();iso.new(interchange_level=3,joliet=3,vol_ident='SOURCE');iso.add_directory(iso_path='/WIN98',joliet_path='/win98');iso.add_file(str(payload),iso_path='/WIN98/PAYLOAD.CAB;1',joliet_path='/win98/payload.cab');iso.add_file(str(setup),iso_path='/WIN98/W98SETUP.BIN;1',joliet_path='/win98/w98setup.bin');iso.add_file(str(boot),iso_path='/START.IMG;1',joliet_path='/start.img');iso.add_eltorito('/START.IMG;1',bootcatfile='/SOURCE.CAT;1',joliet_bootcatfile='/source.cat',media_name='floppy',boot_load_size=2880);iso.write(str(source));iso.close()
            component=rule(a,b,'test-one','one.bin');installer=rule(setup.read_bytes(),b'current installer','test-setup','w98setup.bin')
            for name,data in [('component.json',component),('setup.json',installer)]:(app/'patches'/name).write_text(json.dumps(data))
            profile=dict(format='win9xon386-profile-v1',id='98fe',source=dict(bytes=source.stat().st_size,sha256=hashlib.sha256(source.read_bytes()).hexdigest()),cabinet_directory='WIN98',boot=dict(bytes=1474560,sha256=hashlib.sha256(boot_data).hexdigest(),media=2,load_segment=0,load_sectors=1),installer=dict(path='win98/w98setup.bin',recipe='patches/setup.json'),components=[dict(name='one.bin',recipe='patches/component.json',input_sha256=component['input_sha256'],output_sha256=component['output_sha256'])],iso=dict(volume_id='WIN9X386',epoch='2000-09-14T00:00:00Z'))
            (app/'profiles/98fe.json').write_text(json.dumps(profile));output=root/'current.iso';result=Builder(app,'98fe',source,root/'work',output,log=lambda x:None).run();self.assertEqual(result['status'],'complete');self.assertTrue(result['iso']['all_payload_hashes_verified'])
            second=root/'resumed.iso';resumed=resume_master(root/'work',second,log=lambda x:None);self.assertEqual(resumed['sha256'],result['iso']['sha256'])
            blocked=root/'blocked.iso';blocked.with_suffix('.iso.build.json').write_text('previous evidence')
            with self.assertRaises(ValueError):resume_master(root/'work',blocked,log=lambda x:None)
            self.assertFalse(blocked.exists());self.assertEqual(blocked.with_suffix('.iso.build.json').read_text(),'previous evidence')
            bad=root/'bad.iso';bad.write_bytes(b'not an ISO')
            with self.assertRaises(ValueError):Builder(app,'98fe',bad,root/'wrong-work',root/'wrong-output.iso',log=lambda x:None)
            self.assertFalse((root/'wrong-work').exists());self.assertFalse((root/'wrong-output.iso').exists())

if __name__=='__main__':unittest.main(verbosity=2)
