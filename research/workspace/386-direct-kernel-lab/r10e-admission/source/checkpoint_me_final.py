"""Keep the latest raw disk and add a fully verified compact current checkpoint."""
from common import *
import types
case=O/'windows/me-graphics-8';assert read('windows/me-graphics-8/results.json')['clean_guest_shutdown_verified'] and not (case/'disk-checkpoint.json').exists()
s=(D/'source/disk_delta.py').read_text().replace('current R10d private checkpoint','current R10e private checkpoint');m=types.ModuleType('final_private_delta');exec(compile(s,'final-private-delta','exec'),m.__dict__);m.compact('me-graphics-8')
