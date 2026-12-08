' Cloud-DJ tray launcher - starts the tray supervisor with NO console window.
' Used by the desktop shortcut and the Startup folder entry.
Set fso = CreateObject("Scripting.FileSystemObject")
appDir = fso.GetParentFolderName(WScript.ScriptFullName)
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = appDir
sh.Run """" & appDir & "\.venv\Scripts\pythonw.exe"" """ & appDir & "\cloud_dj_tray.pyw""", 0, False
