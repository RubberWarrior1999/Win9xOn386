from pathlib import Path
import hashlib,tempfile,unittest
from win9x.source_identity import verify
from win9x.media import check_volume

class SourceIdentityTests(unittest.TestCase):
    def test_published_pair_and_observed_sha256(self):
        data=b'complete synthetic source'
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'source';p.write_bytes(data);expected=dict(bytes=len(data),md5=hashlib.md5(data).hexdigest(),sha1=hashlib.sha1(data).hexdigest());r=verify(p,expected);self.assertEqual(r['sha256'],hashlib.sha256(data).hexdigest())
            expected['sha1']='0'*40
            with self.assertRaises(ValueError):verify(p,expected)
    def test_no_single_legacy_checksum(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'source';p.write_bytes(b'data')
            with self.assertRaises(ValueError):verify(p,dict(bytes=4,md5=hashlib.md5(b'data').hexdigest()))
    def test_truncated_volume_rejected(self):
        import struct
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'source.iso';raw=bytearray(17*2048);raw[16*2048:16*2048+7]=b'\x01CD001\x01';struct.pack_into('<I',raw,16*2048+80,100);struct.pack_into('>I',raw,16*2048+84,100);p.write_bytes(raw)
            with self.assertRaises(ValueError):check_volume(p)

if __name__=='__main__':unittest.main(verbosity=2)
