"""Native, bounded ReadProcessMemory diagnostic; never inject or modify target memory."""
from pathlib import Path
E = Path(__file__).resolve().parents[2]
R = E/'integration-round2'
health = (R/'source/native_health_probe.c').read_text()
assert health.count('void WINAPI entry(void)') == 1
health = health[:health.index('void WINAPI entry(void)')]
health = health.replace('A:\\\\R10STAT.BIN', 'A:\\\\R10READ.BIN')
health += r'''
static BYTE transfer[65536];
static void output(const char *name, DWORD bytes) {
    HANDLE f = CreateFileA(name, GENERIC_WRITE, FILE_SHARE_READ, 0, CREATE_ALWAYS, 0, 0);
    DWORD written = 0; BOOL ok = FALSE;
    if (f != INVALID_HANDLE_VALUE) {
        ok = WriteFile(f, transfer, bytes, &written, 0);
        FlushFileBuffers(f); CloseHandle(f);
    }
    note(44, ok, written, bytes, ok ? 0 : GetLastError(), 0, 0, 0); save();
}
static BOOL copy(HANDLE target, DWORD address, DWORD bytes) {
    note(41, address, bytes, 0, 0, 0, 0, 0); save();
    SIZE_T got = 0; BOOL ok = ReadProcessMemory(target, (void *)address, transfer, bytes, &got);
    note(42, address, bytes, ok, got, ok ? 0 : GetLastError(), 0, 0); save();
    return ok && got == bytes;
}
static void target_memory(void) {
    HANDLE target = OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, FALSE, TARGET_PROBE_PID);
    note(40, (DWORD)target, target ? 0 : GetLastError(), TARGET_PROBE_PID, 0, 0, 0, 0); save();
    if (!target) return;
    if (!copy(target, 0x420000, 4096)) { CloseHandle(target); return; }
    BOOL signed_mailbox = TRUE;
    for (DWORD i = 0; i < 8; i++) if (transfer[i] != (BYTE)"W9XPR10\0"[i]) signed_mailbox = FALSE;
    for (DWORD i = 0; i < 16; i++) if (transfer[0x3c0+i] != parent_identity[i]) signed_mailbox = FALSE;
    note(43, signed_mailbox, ((DWORD *)transfer)[3], ((DWORD *)transfer)[5],
         ((DWORD *)transfer)[301], ((DWORD *)transfer)[302], 0, 0); save();
    if (!signed_mailbox || ((DWORD *)transfer)[301] != TARGET_PROBE_PID) {
        CloseHandle(target); return;
    }
    output("A:\\R10S.BIN", 4096);
    if (copy(target, 0x40fc84, 4)) {
        DWORD count = *(DWORD *)transfer; note(45, count, 0, 0, 0, 0, 0, 0); save();
        if (count <= 2040 && copy(target, 0x40fca0, 256+32*count))
            output("A:\\R10J.BIN", 256+32*count);
    }
    CloseHandle(target);
}
static void wave_query(void) {
    note(60, 0, 0, 0, 0, 0, 0, 0); save();
    HMODULE mm = LoadLibraryA("WINMM.DLL");
    typedef UINT (WINAPI *NUM)(void);
    NUM number = mm ? (NUM)GetProcAddress(mm, "waveOutGetNumDevs") : 0;
    note(61, (DWORD)mm, (DWORD)number, 0, 0, 0, 0, 0); save();
    if (number) { UINT n = number(); note(62, n, 0, 0, 0, 0, 0, 0); save(); }
    if (mm) FreeLibrary(mm);
}
void WINAPI entry(void) {
    SetErrorMode(SEM_FAILCRITICALERRORS);
    stage = 1; save(); basic(); processes(); stage = 2; save();
    target_memory(); stage = 3; save(); wave_query(); stage = 5; save(); ExitProcess(0);
}
'''
generated = R/'source/native_memory_probe.c'
assert not generated.exists()
generated.write_text(health)
builder = (R/'source/build_native_health_probe.py').read_text()
builder = builder.replace('guest-native-health-r1', 'guest-native-memory-r2')
builder = builder.replace('native_health_probe.c', 'native_memory_probe.c')
builder = builder.replace('R10STAT.EXE', 'R10READ.EXE')
builder = builder.replace('bounded-native-process-and-device-health', 'bounded-native-readprocessmemory-and-wave-query')
exec(compile(builder, 'same-import-verified-native-memory-builder', 'exec'),
     {'__name__': 'native_memory_build', '__file__': str(__file__)})
