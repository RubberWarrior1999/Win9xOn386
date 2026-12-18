"""Compile-only i386 ABI audit of the actual helper's SDK declarations."""
from pathlib import Path
import sys, subprocess
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
R=E/'integration-round2';out=R/'native-audio-abi-audit'
assert not out.exists();out.mkdir()
source=r'''
#define COBJMACROS
#define DIRECTSOUND_VERSION 0x0700
#include <windows.h>
#include <mmsystem.h>
#include <dsound.h>
_Static_assert(sizeof(void*)==4,"32-bit pointers");
_Static_assert(sizeof(BOOL)==4,"BOOL is not short");
_Static_assert(sizeof(HRESULT)==4,"HRESULT width");
_Static_assert(sizeof(DWORD)==4,"DWORD width");
_Static_assert(sizeof(WAVEFORMATEX)==18,"WAVEFORMATEX layout");
_Static_assert(sizeof(WAVEOUTCAPSA)==52,"ANSI wave caps layout");
_Static_assert(sizeof(DSBUFFERDESC)==36,"DirectX7 buffer descriptor layout");
_Static_assert(sizeof(IDirectSoundVtbl)==44,"Classic IDirectSound vtable layout");
typedef HRESULT(WINAPI *DSF)(GUID*,LPDIRECTSOUND*,IUnknown*);
_Static_assert(sizeof(DSF)==4,"stdcall function pointer width");
void audit_only(void){}
'''
src=out/'abi.c';src.write_text(source,encoding='utf-8')
bin=P.parent/'86box-ezra-local/deps/ucrt64/bin';env=dict(os.environ,PATH=str(bin)+';'+os.environ.get('PATH',''))
flags=['-m32','-march=i386','-mno-sse','-mno-mmx','-O2','-ffreestanding','-fno-builtin','-fno-stack-protector','-fno-asynchronous-unwind-tables','-fno-unwind-tables']
result=subprocess.run([str(bin/'gcc.exe')]+flags+['-c',str(src),'-o',str(out/'abi.obj')],env=env,capture_output=True)
(out/'compile.log').write_bytes(result.stdout+result.stderr)
assert result.returncode==0,result.stderr.decode(errors='replace')
write('integration-round2/native-audio-abi-audit/results.json',{'UTC':now(),'passed':True,'source_SHA256':sha(src),'compiler_SHA256':sha(bin/'gcc.exe'),
 'BOOL_bytes':4,'HRESULT_bytes':4,'pointer_bytes':4,'WAVEFORMATEX_bytes':18,'WAVEOUTCAPSA_bytes':52,'DSBUFFERDESC_bytes':36,'IDirectSound_vtable_bytes':44,
 'same_compiler_flags_as_native_helpers':flags,'scope':'Compile-time SDK ABI, not provider-driver correctness or successful playback',
 'historical_BOOL_short_hypothesis_not_reproduced_by_our_declarations':True})
print('Native helper i386 audio ABI static assertions passed.')
