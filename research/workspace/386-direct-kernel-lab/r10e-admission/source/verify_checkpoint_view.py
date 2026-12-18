"""End-to-end verification of the streaming overlay against the certified hash."""
from checkpoint_view import *
import sys
tag=sys.argv[1];case=(O/'windows'/tag).resolve();assert case.is_relative_to((O/'windows').resolve());v=DeltaView(case);digest=hashlib.sha256();size=0
try:
 while b:=v.read(1024*1024):digest.update(b);size+=len(b)
 assert size==v.meta['logical_bytes'] and digest.hexdigest()==v.meta['target_sha256']
 write(f'windows/{tag}/streaming-view-verification.json',{'UTC':now(),'bytes':size,'sha256':digest.hexdigest(),'matches_independent_original_target_hash':True,'raw_image_created':False,'base_SHA256_rechecked':True,'pack_SHA256_rechecked':True,'maximum_decoded_block_cache_bytes':4*65536})
finally:v.close()
print('Streaming checkpoint view independently reproduces target SHA256 without creating a disk.',flush=True)
