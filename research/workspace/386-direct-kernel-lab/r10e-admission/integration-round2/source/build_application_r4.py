"""Separate application preflight from the known pending DirectSound initialization."""
from pathlib import Path
E = Path(__file__).resolve().parents[2]
R = E/'integration-round2'
s = (R/'guest-apps-r3/application_probe.c').read_text()
s = s.replace('static const BYTE identity[16]=RUN_ID_BYTES;',
              'static volatile BYTE identity[16]=RUN_ID_BYTES;')
old = 'typedef HRESULT(WINAPI*DSF)(GUID*,LPDIRECTSOUND*,IUnknown*);LPDIRECTSOUND ds=0;hr=api[2]?((DSF)api[2])(0,&ds,0):E_FAIL;note(32,hr,(DWORD)ds,0,0,0,0,0);if(ds)IDirectSound_Release(ds);'
assert s.count(old) == 1
s = s.replace(old, 'note(132,0,0,0,0,0,0,0);save(); /* DirectSoundCreate explicitly not attempted in this preflight. */')
s = s.replace('static void preflight(void){',
              'static void preflight(void){S[331]=129;note(129,0,0,0,0,0,0,0);save();')
start = s.index('static void test_audio(void)')
end = s.index('static void launch_game(void)', start)
s = s[:start] + r'''
static void query_audio(void) {
 S[331]=110;note(130,110,0,0,0,0,0,0);save();
 HMODULE mm=LoadLibraryA("WINMM.DLL");
 typedef UINT(WINAPI*NDEV)(void);
 typedef MMRESULT(WINAPI*CAPS)(UINT_PTR,LPWAVEOUTCAPSA,UINT);
 typedef MMRESULT(WINAPI*OPEN)(LPHWAVEOUT,UINT,LPCWAVEFORMATEX,DWORD_PTR,DWORD_PTR,DWORD);
 NDEV nd=mm?(NDEV)GetProcAddress(mm,"waveOutGetNumDevs"):0;
 CAPS getcaps=mm?(CAPS)GetProcAddress(mm,"waveOutGetDevCapsA"):0;
 OPEN query=mm?(OPEN)GetProcAddress(mm,"waveOutOpen"):0;
 UINT n=nd?nd():0;note(110,n,(DWORD)nd,0,0,0,0,0);save();
 if(n&&getcaps){
  S[331]=111;note(130,111,0,0,0,0,0,0);save();
  WAVEOUTCAPSA caps;ZeroMemory(&caps,sizeof(caps));
  MMRESULT result=getcaps(0,&caps,sizeof(caps));
  note(111,result,caps.wMid,caps.wPid,caps.vDriverVersion,caps.dwFormats,caps.wChannels,caps.dwSupport);
  text(112,0,caps.szPname);save();
 }
 if(n&&query){
  S[331]=113;note(130,113,0,0,0,0,0,0);save();
  WAVEFORMATEX fmt;ZeroMemory(&fmt,sizeof(fmt));fmt.wFormatTag=WAVE_FORMAT_PCM;
  fmt.nChannels=1;fmt.nSamplesPerSec=22050;fmt.wBitsPerSample=16;fmt.nBlockAlign=2;fmt.nAvgBytesPerSec=44100;
  MMRESULT result=query(0,WAVE_MAPPER,&fmt,0,0,WAVE_FORMAT_QUERY);
  note(113,result,0,0,0,0,0,0);save();
 }else{note(133,113,n,(DWORD)query,0,0,0,0);save();}
 if(mm)FreeLibrary(mm);S[331]=134;note(134,0,0,0,0,0,0,0);save();
}
''' + s[end:]
assert s.count('preflight();test_audio();done(3);') == 1
s = s.replace('preflight();test_audio();done(3);', 'preflight();query_audio();done(3);')
outsource = R/'source/application_r4.c'
assert not outsource.exists()
outsource.write_text(s, encoding='utf-8')
builder = (R/'source/build_audio_application.py').read_text()
builder = builder.replace('guest-apps-r3', 'guest-apps-r4').replace('source/application_audio.c', 'source/application_r4.c')
exec(compile(builder, 'native-application-r4-import-verified-builder', 'exec'),
     {'__file__': str(__file__), '__name__': 'r10e_apps_r4_build'})
