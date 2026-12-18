#include <windows.h>
#include <tlhelp32.h>
#include <setupapi.h>
#include <cfgmgr32.h>
#include "run_identity.h"

void *memset(void *p, int c, size_t n) {
    volatile BYTE *q = p;
    while (n--) *q++ = (BYTE)c;
    return p;
}
static DWORD logwords[4096], used = 64, stage;
static volatile BYTE identity[16] = RUN_ID_BYTES;
static const BYTE parent_identity[16] = PARENT_RUN_ID_BYTES;

static void note(DWORD kind, DWORD a, DWORD b, DWORD c, DWORD d, DWORD e, DWORD f, DWORD g) {
    if (used + 8 > 4096) { logwords[16]++; return; }
    DWORD values[8] = {kind, a, b, c, d, e, f, g};
    for (DWORD i = 0; i < 8; i++) logwords[used++] = values[i];
}
static void text(DWORD kind, DWORD id, const char *value) {
    DWORD words[6] = {0};
    for (DWORD i = 0; i < 23 && value[i]; i++) ((BYTE *)words)[i] = value[i];
    note(kind, id, words[0], words[1], words[2], words[3], words[4], words[5]);
}
static void save(void) {
    logwords[0] = 0x10e7d1a6; logwords[1] = 1; logwords[2] = used; logwords[3] = stage;
    for (DWORD i = 0; i < 16; i++) {
        ((BYTE *)logwords)[16+i] = identity[i];
        ((BYTE *)logwords)[32+i] = parent_identity[i];
    }
    logwords[12] = TARGET_PROBE_PID; logwords[13] = GetCurrentProcessId();
    logwords[14] = GetCurrentThreadId(); logwords[15] = GetTickCount();
    HANDLE file = CreateFileA("A:\\R10READ.BIN", GENERIC_WRITE, FILE_SHARE_READ,
                              0, CREATE_ALWAYS, 0, 0);
    if (file != INVALID_HANDLE_VALUE) {
        DWORD written = 0;
        WriteFile(file, logwords, used * 4, &written, 0);
        FlushFileBuffers(file); CloseHandle(file);
    }
}
static void basic(void) {
    SYSTEM_INFO system;
    ZeroMemory(&system, sizeof(system)); GetSystemInfo(&system);
    note(10, system.dwProcessorType, system.wProcessorLevel, system.wProcessorRevision,
         system.dwNumberOfProcessors, system.dwPageSize, system.dwAllocationGranularity, 0);
    HDC dc = GetDC(0);
    note(11, GetDeviceCaps(dc, HORZRES), GetDeviceCaps(dc, VERTRES),
         GetDeviceCaps(dc, BITSPIXEL), GetDeviceCaps(dc, PLANES),
         GetDeviceCaps(dc, TECHNOLOGY), GetDeviceCaps(dc, NUMCOLORS), 0);
    ReleaseDC(0, dc);
    DWORD drives = GetLogicalDrives(); note(12, drives, 0, 0, 0, 0, 0, 0);
    for (DWORD i = 2; i < 26; i++) if (drives & (1u << i)) {
        char root[] = "A:\\"; root[0] = (char)('A' + i);
        UINT type = GetDriveTypeA(root);
        if (type != DRIVE_FIXED) { note(13, i, type, 0, 0, 0, 0, 0); continue; }
        DWORD sectors = 0, bytes = 0, free = 0, total = 0;
        BOOL ok = GetDiskFreeSpaceA(root, &sectors, &bytes, &free, &total);
        note(13, i, type, ok, ok ? 0 : GetLastError(), sectors, bytes, free);
        note(14, i, total, 0, 0, 0, 0, 0);
    }
}
static void processes(void) {
    HANDLE target = OpenProcess(PROCESS_QUERY_INFORMATION, FALSE, TARGET_PROBE_PID);
    DWORD open_error = target ? 0 : GetLastError(), code = 0;
    BOOL ok = target && GetExitCodeProcess(target, &code);
    note(18, (DWORD)target, open_error, ok, code, ok ? 0 : GetLastError(), 0, 0);
    if (target) CloseHandle(target);
    HMODULE kernel = GetModuleHandleA("KERNEL32.DLL");
    typedef HANDLE(WINAPI *SNAPSHOT)(DWORD, DWORD);
    typedef BOOL(WINAPI *PROCESS)(HANDLE, LPPROCESSENTRY32);
    SNAPSHOT snapshot = (SNAPSHOT)GetProcAddress(kernel, "CreateToolhelp32Snapshot");
    PROCESS first = (PROCESS)GetProcAddress(kernel, "Process32First");
    PROCESS next = (PROCESS)GetProcAddress(kernel, "Process32Next");
    note(19, (DWORD)snapshot, (DWORD)first, (DWORD)next, 0, 0, 0, 0);
    if (!snapshot || !first || !next) return;
    HANDLE handle = snapshot(TH32CS_SNAPPROCESS, 0);
    if (handle == INVALID_HANDLE_VALUE) { note(22, GetLastError(), 0, 0, 0, 0, 0, 0); return; }
    PROCESSENTRY32 item; ZeroMemory(&item, sizeof(item)); item.dwSize = sizeof(item);
    BOOL found = first(handle, &item); DWORD count = 0;
    while (found && count++ < 96) {
        note(20, item.th32ProcessID, item.th32ParentProcessID, item.cntThreads,
             item.pcPriClassBase, item.dwFlags, item.th32ProcessID == TARGET_PROBE_PID, 0);
        text(21, item.th32ProcessID, item.szExeFile);
        item.dwSize = sizeof(item); found = next(handle, &item);
    }
    note(22, count, found, 0, 0, 0, 0, 0); CloseHandle(handle);
}
static void devices(void) {
    HMODULE setup = LoadLibraryA("SETUPAPI.DLL"), config = LoadLibraryA("CFGMGR32.DLL");
    typedef HDEVINFO(WINAPI *GET)(const GUID *, PCSTR, HWND, DWORD);
    typedef BOOL(WINAPI *ENUM)(HDEVINFO, DWORD, PSP_DEVINFO_DATA);
    typedef BOOL(WINAPI *PROP)(HDEVINFO, PSP_DEVINFO_DATA, DWORD, PDWORD, PBYTE, DWORD, PDWORD);
    typedef BOOL(WINAPI *DESTROY)(HDEVINFO);
    typedef CONFIGRET(WINAPI *STATUS)(PULONG, PULONG, DEVINST, ULONG);
    GET get = setup ? (GET)GetProcAddress(setup, "SetupDiGetClassDevsA") : 0;
    ENUM enumerate = setup ? (ENUM)GetProcAddress(setup, "SetupDiEnumDeviceInfo") : 0;
    PROP property = setup ? (PROP)GetProcAddress(setup, "SetupDiGetDeviceRegistryPropertyA") : 0;
    DESTROY destroy = setup ? (DESTROY)GetProcAddress(setup, "SetupDiDestroyDeviceInfoList") : 0;
    STATUS status = config ? (STATUS)GetProcAddress(config, "CM_Get_DevNode_Status") : 0;
    note(29, (DWORD)setup, (DWORD)config, (DWORD)get, (DWORD)enumerate,
         (DWORD)property, (DWORD)status, 0); save();
    if (!get || !enumerate || !property || !destroy || !status) return;
    const GUID media = {0x4d36e96c, 0xe325, 0x11ce, {0xbf,0xc1,0x08,0,0x2b,0xe1,0x03,0x18}};
    HDEVINFO info = get(&media, 0, 0, DIGCF_PRESENT);
    if (info == INVALID_HANDLE_VALUE) { note(34, GetLastError(), 0, 0, 0, 0, 0, 0); return; }
    for (DWORD i = 0; i < 48; i++) {
        SP_DEVINFO_DATA device; ZeroMemory(&device, sizeof(device)); device.cbSize = sizeof(device);
        if (!enumerate(info, i, &device)) { note(34, i, GetLastError(), 0, 0, 0, 0, 0); break; }
        ULONG flags = 0, problem = 0; CONFIGRET result = status(&flags, &problem, device.DevInst, 0);
        note(30, i, device.DevInst, result, flags, problem, 0, 0);
        DWORD props[3] = {SPDRP_DEVICEDESC, SPDRP_HARDWAREID, SPDRP_SERVICE};
        for (DWORD j = 0; j < 3; j++) {
            char value[128]; DWORD type = 0, needed = 0; ZeroMemory(value, sizeof(value));
            BOOL ok = property(info, &device, props[j], &type, (BYTE *)value, sizeof(value), &needed);
            if (ok) text(31+j, device.DevInst, value);
            else note(35, device.DevInst, props[j], GetLastError(), type, needed, 0, 0);
        }
        save();
    }
    destroy(info);
}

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
