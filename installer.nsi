Name "Ali Assistant"
OutFile "Ali_Setup.exe"
InstallDir "$PROGRAMFILES\AliAssistant"
RequestExecutionLevel admin
Page directory
Page instfiles
Section
  SetOutPath "$INSTDIR"
  File "dist\AliAssistant.exe"
  CreateShortcut "$DESKTOP\Ali.lnk" "$INSTDIR\AliAssistant.exe"
  CreateShortcut "$SMPROGRAMS\Ali.lnk" "$INSTDIR\AliAssistant.exe"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
SectionEnd
Section "Uninstall"
  Delete "$INSTDIR\AliAssistant.exe"
  Delete "$DESKTOP\Ali.lnk"
  RMDir "$INSTDIR"
SectionEnd
