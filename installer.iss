; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{C505DA48-32E4-5CF7-8A1E-6D1B14AE5AA2}
AppName=LED Solitaire
AppVersion={#AppVersion}
AppVerName=LED Solitaire {#AppVersion}
DefaultDirName={autopf}\LED Solitaire
DefaultGroupName=LED Solitaire
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDSolitaireSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDSolitaire.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDSolitaire\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Solitaire"; Filename: "{app}\LEDSolitaire.exe"
Name: "{autodesktop}\LED Solitaire"; Filename: "{app}\LEDSolitaire.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDSolitaire.exe"; Description: "&Play LED Solitaire now"; Flags: nowait postinstall skipifsilent
