"""Reconstruct guest VGA mode 12h from captured emulated VRAM, not host UI."""
from pathlib import Path
import zlib,struct
root=Path(__file__).resolve().parent;out=root/'reports/setup-386'
p=out/'vram-2afac562000-current.bin';d=p.read_bytes()
palette=[(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),(170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),(255,85,255),(255,255,85),(255,255,255)]
def chunk(name,data):return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
for base in [0x22020,0x42020,0x62020,0x82020]:
 raw=bytearray()
 for y in range(480):
  raw.append(0)
  for x in range(80):
   at=base+(y*80+x)*4;planes=d[at:at+4]
   for bit in range(7,-1,-1):raw.append(sum(((planes[p]>>bit)&1)<<p for p in range(4)))
 png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',640,480,8,3,0,0,0))+chunk(b'PLTE',bytes(c for color in palette for c in color))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b'')
 path=out/f'guest-vga-{base:x}.png';path.write_bytes(png);print(path)
