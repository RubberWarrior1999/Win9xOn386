from pathlib import Path
import hashlib,json,sys,tempfile,unittest
from win9x.startup import fat12,validate,reconstruct

class StartupTests(unittest.TestCase):
    def fixture(self):
        template=bytearray(512);template[:3]=b'\xeb\x3c\x90';template[510:]=b'\x55\xaa'
        files=[('IO.SYS',b'synthetic loader'*100,0x27),('COMMAND.COM',b'synthetic shell'*80,0x20),('AUTOEXEC.BAT',b'@ECHO OFF\r\n',0x20)]
        return bytes(template),files
    def test_geometry_and_fat12_entries_readback(self):
        template,files=self.fixture();image=fat12(template,files);validate(image,files)
        self.assertEqual(len(image),1474560);self.assertEqual(image[21],0xf0);self.assertEqual(image[510:512],b'\x55\xaa')
        self.assertEqual(image[62:510],template[62:510]);self.assertEqual(image,fat12(template,files))
    def test_corrupt_fat_or_payload_rejected(self):
        template,files=self.fixture();image=bytearray(fat12(template,files));image[33*512]^=1
        with self.assertRaises(ValueError):validate(bytes(image),files)
        image=bytearray(fat12(template,files));image[512+8]^=1
        with self.assertRaises(ValueError):validate(bytes(image),files)
    def test_invalid_names_duplicates_and_overflow_rejected(self):
        template,files=self.fixture()
        for values in [files+[files[0]],files+[('../BAD',b'x',0x20)],[('IO.SYS',b'x'*1474560,0x27)]]:
            with self.assertRaises(ValueError):fat12(template,values)
    @unittest.skipUnless(sys.platform=='win32','Native FDI startup reconstruction')
    def test_native_cab_to_startup_and_source_identity_rejection(self):
        from test_cabinet import make_cab
        template,files=self.fixture();payload=make_cab([('loader.ebd',files[0][1]),('shell.ebd',files[1][1])]);source=payload+template
        def identity(data):return dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);path=root/'original.iso';path.write_bytes(source)
            rows=[dict(logical='WIN9X/BASE2.CAB',offset=0,**identity(payload)),dict(logical='WIN9X/FORMAT.COM',offset=len(payload),**identity(template))]
            rule=dict(format='win9xon386-startup-v1',inputs={r['logical']:dict(bytes=r['bytes'],sha256=r['sha256']) for r in rows},template=dict(input='FORMAT.COM',offset=0,sha256=hashlib.sha256(template).hexdigest()),files=[dict(name='IO.SYS',cabinet='BASE2.CAB',member='loader.ebd',attributes=0x27,**identity(files[0][1])),dict(name='COMMAND.COM',cabinet='BASE2.CAB',member='shell.ebd',**identity(files[1][1])),dict(name='AUTOEXEC.BAT',text=files[2][1].decode('ascii'))],output_sha256=hashlib.sha256(fat12(template,files)).hexdigest())
            self.assertEqual(reconstruct(path,rows,root,rule),fat12(template,files));path.write_bytes(b'X'+source[1:]);second=root/'second';second.mkdir()
            with self.assertRaises(ValueError):reconstruct(path,rows,second,rule)

if __name__=='__main__':unittest.main(verbosity=2)
