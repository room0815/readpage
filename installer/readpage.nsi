Unicode true
!include "MUI2.nsh"

!ifndef STAGING_DIR
  !error "STAGING_DIR is required (pass /DSTAGING_DIR=... to makensis)"
!endif
!ifndef OUT_FILE
  !define OUT_FILE "ReadPage-Setup-1.0.0.exe"
!endif

Name "朗页 1.0.0"
OutFile "${OUT_FILE}"
InstallDir "$LOCALAPPDATA\Programs\ReadPage"
InstallDirRegKey HKCU "Software\ReadPage" "InstallDir"
RequestExecutionLevel user
SetCompressor /SOLID lzma
SetCompressorDictSize 64
ShowInstDetails nevershow
ShowUninstDetails nevershow

VIProductVersion "1.0.0.0"
VIAddVersionKey "ProductName" "朗页 ReadPage"
VIAddVersionKey "FileDescription" "朗页 ReadPage 安装程序"
VIAddVersionKey "CompanyName" "竹意飞梦"
VIAddVersionKey "FileVersion" "1.0.0.0"
VIAddVersionKey "LegalCopyright" "Copyright (c) 2026 竹意飞梦 (MIT License)"

!ifdef ICON_FILE
  Icon "${ICON_FILE}"
  UninstallIcon "${ICON_FILE}"
!endif

!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_RUN "$INSTDIR\ReadPage.exe"
!define MUI_FINISHPAGE_RUN_TEXT "立即打开朗页"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "SimpChinese"

Section "朗页" SEC01
  SectionIn RO
  SetOutPath "$INSTDIR"
  File /r "${STAGING_DIR}\*.*"
  IfFileExists "$INSTDIR\朗页.exe" 0 +2
    Rename "$INSTDIR\朗页.exe" "$INSTDIR\ReadPage.exe"
  WriteRegStr HKCU "Software\ReadPage" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "DisplayName" "朗页"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "DisplayVersion" "1.0.0"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "Publisher" "竹意飞梦"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "DisplayIcon" "$INSTDIR\ReadPage.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "UninstallString" '"$INSTDIR\卸载.exe"'
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页" "NoRepair" 1
  WriteUninstaller "$INSTDIR\卸载.exe"
  CreateShortCut "$DESKTOP\朗页.lnk" "$INSTDIR\ReadPage.exe" "" "$INSTDIR\ReadPage.exe" 0
  CreateDirectory "$SMPROGRAMS\朗页"
  CreateShortCut "$SMPROGRAMS\朗页\朗页.lnk" "$INSTDIR\ReadPage.exe" "" "$INSTDIR\ReadPage.exe" 0
  CreateShortCut "$SMPROGRAMS\朗页\卸载 朗页.lnk" "$INSTDIR\卸载.exe"
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\朗页.lnk"
  Delete "$SMPROGRAMS\朗页\朗页.lnk"
  Delete "$SMPROGRAMS\朗页\卸载 朗页.lnk"
  RMDir "$SMPROGRAMS\朗页"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\朗页"
  DeleteRegKey HKCU "Software\ReadPage"
SectionEnd
