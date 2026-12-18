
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
