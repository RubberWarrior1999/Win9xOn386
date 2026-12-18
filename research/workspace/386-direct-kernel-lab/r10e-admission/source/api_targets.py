"""Public Win32 API call contracts: DLL,name,argc,string0,string1,outDWORDarg."""
TARGETS=[
 ('ADVAPI32.dll','RegOpenKeyExA',5,1,-1,4),('ADVAPI32.dll','RegOpenKeyA',3,1,-1,2),('ADVAPI32.dll','RegCreateKeyExA',9,1,-1,7),('ADVAPI32.dll','RegCreateKeyA',3,1,-1,2),
 ('ADVAPI32.dll','RegQueryValueExA',6,1,-1,4),('ADVAPI32.dll','RegQueryValueA',4,1,-1,2),('ADVAPI32.dll','RegSetValueExA',6,1,-1,-1),('ADVAPI32.dll','RegDeleteKeyA',2,1,-1,-1),('ADVAPI32.dll','RegCloseKey',1,-1,-1,-1),
 ('KERNEL32.dll','CreateFileA',7,0,-1,-1),('KERNEL32.dll','GetFileAttributesA',1,0,-1,-1),('KERNEL32.dll','GetProcAddress',2,1,-1,-1),('KERNEL32.dll','LoadLibraryA',1,0,-1,-1),('KERNEL32.dll','LoadLibraryExA',3,0,-1,-1),('KERNEL32.dll','GetLastError',0,-1,-1,-1),('KERNEL32.dll','OpenFile',3,0,-1,-1),('KERNEL32.dll','_lopen',2,0,-1,-1),('KERNEL32.dll','FindFirstFileA',2,0,-1,1),
 ('SETUPAPI.dll','SetupOpenInfFileA',4,0,-1,-1),('SETUPAPI.dll','SetupFindFirstLineA',4,1,2,-1),('SETUPAPI.dll','SetupGetLineTextA',7,2,3,-1),
 ('KERNEL32.dll','CopyFileA',3,0,1,-1),('KERNEL32.dll','MoveFileA',2,0,1,-1),('KERNEL32.dll','DeleteFileA',1,0,-1,-1),('KERNEL32.dll','GetFullPathNameA',4,0,-1,3),('KERNEL32.dll','GetTempFileNameA',4,0,1,3),
 ('SETUPAPI.dll','SetupCopyOEMInfA',8,0,1,6),('SETUPAPI.dll','SetupOpenAppendInfFileA',3,0,-1,2),('SETUPAPI.dll','SetupInstallFilesFromInfSectionA',6,3,4,-1),('SETUPAPI.dll','SetupInstallFromInfSectionA',11,2,-1,-1),('SETUPAPI.dll','SetupDiInstallDevice',2,-1,-1,-1),('SETUPAPI.dll','SetupGetInfInformationA',5,-1,-1,4)]
