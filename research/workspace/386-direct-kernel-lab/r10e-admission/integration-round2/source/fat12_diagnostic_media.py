"""Small standard FAT12 diagnostic media; no Windows installation files."""
from pathlib import Path
import struct

def read_file(path, wanted):
    image = Path(path).read_bytes()
    bps = struct.unpack_from('<H', image, 11)[0]
    spc, reserved, copies = image[13], struct.unpack_from('<H', image, 14)[0], image[16]
    entries, fat_sectors = struct.unpack_from('<H', image, 17)[0], struct.unpack_from('<H', image, 22)[0]
    assert bps == 512 and spc == 1 and copies == 2
    fat = image[reserved*bps:(reserved+fat_sectors)*bps]
    assert fat == image[(reserved+fat_sectors)*bps:(reserved+2*fat_sectors)*bps], 'FAT copies differ; incomplete media write'
    root = (reserved+copies*fat_sectors)*bps
    data = root + ((entries*32+bps-1)//bps)*bps
    name, _, extension = wanted.upper().partition('.')
    key = (name.ljust(8)+extension.ljust(3)).encode('ascii')
    row = next(image[p:p+32] for p in range(root, root+entries*32, 32) if image[p:p+11] == key)
    cluster, size = struct.unpack_from('<H', row, 26)[0], struct.unpack_from('<I', row, 28)[0]
    out = bytearray(); seen = set()
    while 2 <= cluster < 0xff8:
        assert cluster not in seen and len(seen) < 2848
        seen.add(cluster); offset = data+(cluster-2)*bps
        out.extend(image[offset:offset+bps])
        at = cluster+cluster//2
        value = int.from_bytes(fat[at:at+2], 'little')
        cluster = (value >> 4) & 0xfff if cluster & 1 else value & 0xfff
    assert len(out) >= size
    return bytes(out[:size])

def create(path, files, serial):
    destination = Path(path)
    assert not destination.exists() and len(files) <= 224
    image = bytearray(1474560)
    image[:3] = bytes.fromhex('eb3c90'); image[3:11] = b'R10EDATA'
    struct.pack_into('<H', image, 11, 512); image[13] = 1
    struct.pack_into('<H', image, 14, 1); image[16] = 2
    struct.pack_into('<H', image, 17, 224); struct.pack_into('<H', image, 19, 2880)
    image[21] = 0xf0; struct.pack_into('<H', image, 22, 9)
    struct.pack_into('<HH', image, 24, 18, 2)
    image[38] = 0x29; struct.pack_into('<I', image, 39, serial)
    image[43:54] = b'R10E HEALTH'; image[54:62] = b'FAT12   '
    image[62:66] = bytes.fromhex('faf4ebfd')  # Data-only: cannot boot an OS or write a disk.
    image[510:512] = bytes.fromhex('55aa')
    fat = bytearray(4608); fat[:3] = bytes.fromhex('f0ffff')
    cluster = 2
    def set_entry(index, value):
        at = index+index//2
        old = int.from_bytes(fat[at:at+2], 'little')
        new = (old & 0x000f) | (value << 4) if index & 1 else (old & 0xf000) | value
        fat[at:at+2] = new.to_bytes(2, 'little')
    for index, (filename, payload) in enumerate(files.items()):
        name, _, extension = filename.upper().partition('.')
        assert 1 <= len(name) <= 8 and len(extension) <= 3
        count = (len(payload)+511)//512; start = cluster
        assert cluster+count < 2849
        for part in range(count):
            current = cluster+part
            set_entry(current, current+1 if part+1 < count else 0xfff)
            offset = 16896+(current-2)*512
            block = payload[part*512:(part+1)*512]
            image[offset:offset+len(block)] = block
        cluster += count
        at = 9728+index*32
        image[at:at+11] = (name.ljust(8)+extension.ljust(3)).encode('ascii'); image[at+11] = 0x20
        struct.pack_into('<H', image, at+24, 0x21)
        struct.pack_into('<H', image, at+26, start); struct.pack_into('<I', image, at+28, len(payload))
    image[512:5120] = fat; image[5120:9728] = fat
    with destination.open('xb') as output:
        output.write(image)
    for filename, payload in files.items():
        assert read_file(destination, filename) == payload

