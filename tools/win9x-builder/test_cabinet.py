from pathlib import Path
import random,struct,tempfile,sys,unittest,zlib
from win9x import cabinet as cab

def make_cab(files):
    raw=b''.join(data for name,data in files);table=bytearray();offset=0
    for name,data in files:
        table+=struct.pack('<II4H',len(data),offset,0,0,0,0x20)+name.encode()+b'\0';offset+=len(data)
    stream=b''.join(cab.data_block(p,n) for p,n in cab.compress(raw))
    start=44+len(table);out=bytearray(36);out[:4]=b'MSCF';struct.pack_into('<I',out,8,start+len(stream));struct.pack_into('<I',out,16,44);out[24:26]=bytes([3,1]);struct.pack_into('<5H',out,26,1,len(files),0,0x386,0)
    return bytes(out)+struct.pack('<IHH',start,len(cab.compress(raw)),1)+table+stream

class CabinetTests(unittest.TestCase):
    def test_checksum_tail_orders(self):
        self.assertEqual(cab.checksum(bytes([1,2,3])),0x010203)
        self.assertEqual(cab.checksum(bytes([1,2,3,4,5,6])),0x04030201^0x0506)
    def test_mszip_dictionary_roundtrip(self):
        raw=random.Random(386).randbytes(32768)*3+b'end';history=b'';out=bytearray()
        for payload,n in cab.compress(raw):
            d=zlib.decompressobj(-15,zdict=history) if history else zlib.decompressobj(-15)
            b=d.decompress(payload[2:])+d.flush();self.assertEqual(len(b),n);out+=b;history=(history+b)[-32768:]
        self.assertEqual(out,raw)
    def test_parse_and_identity_rebuild(self):
        raw=make_cab([('ONE.BIN',b'A'*20000),('TWO.BIN',b'BC'*20000)])
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'one.cab';p.write_bytes(raw);c=cab.parse(p);self.assertEqual(len(cab.members({c['name']:c},[(c['name'],0)])),2);self.assertEqual(cab.rebuild(c,{},{}),raw)
    def test_bad_header_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'bad.cab';p.write_bytes(b'MSCF'+bytes(40))
            with self.assertRaises(ValueError):cab.parse(p)
    def test_fragment_reassembly(self):
        blocks=cab.compress(b'abcdef'*12000);chain=[('A.CAB',0),('B.CAB',0),('C.CAB',0)];streams=cab.split_streams(blocks,chain,[0,0]);pieces=[];lengths=[]
        for node in chain:
            for b in streams[node]:pieces.append(b[8:]);lengths.append(struct.unpack_from('<H',b,6)[0])
        self.assertEqual(b''.join(pieces),b''.join(p for p,n in blocks));self.assertEqual(sum(lengths),72000)
    @unittest.skipUnless(sys.platform=='win32','Windows Cabinet.dll control')
    def test_native_fdi_and_checksums(self):
        from win9x.fdi import extract
        files=[('ONE.BIN',random.Random(386).randbytes(33001)),('TWO.BIN',b'hello'*10001)]
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);p=root/'one.cab';p.write_bytes(make_cab(files));out=root/'files';r=extract(p,out,[name for name,data in files]);self.assertTrue(r['Microsoft_FDICopy_success'],r);self.assertFalse(r['callback_errors'],r)
            for name,data in files:self.assertEqual((out/name).read_bytes(),data)

if __name__=='__main__':unittest.main(verbosity=2)
