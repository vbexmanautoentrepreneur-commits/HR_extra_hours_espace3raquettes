[Setup]
AppName=Espace_3_raquettes_manage_heures_supp
AppVersion=1.0
DefaultDirName={pf}\Espace_3_raquettes_manage_heures_supp
DefaultGroupName=Espace_3_raquettes_manage_heures_supp
OutputDir=output
OutputBaseFilename=Espace_3_raquettes_manage_heures_supp-Setup
Compression=lzma
SolidCompression=yes

[Files]
Source: "..\pyinstaller\release\Espace_3_raquettes_manage_heures_supp.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\SportHours"; Filename: "{app}\Espace_3_raquettes_manage_heures_supp.exe"
Name: "{commondesktop}\SportHours"; Filename: "{app}\Espace_3_raquettes_manage_heures_supp.exe"

[Run]
Filename: "{app}\Espace_3_raquettes_manage_heures_supp.exe"; Description: "Lancer SportHours"; Flags: nowait postinstall skipifsilent