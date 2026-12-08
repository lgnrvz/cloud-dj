' Cloud-DJ hidden server launcher - runs start-cloud-dj.cmd with NO console window.
' Used by the boot task (runs before anyone logs in) and as the plain "start server" path.
Set fso = CreateObject("Scripting.FileSystemObject")
appDir = fso.GetParentFolderName(WScript.ScriptFullName)
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = appDir
sh.Run """" & appDir & "\start-cloud-dj.cmd""", 0, False
