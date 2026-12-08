@echo off
cd /d "C:\Users\Trackerteer\cloud-dj"
set PORT=5050
set "PATH=C:\Users\Trackerteer\AppData\Local\Microsoft\WinGet\Links;C:\Users\Trackerteer\AppData\Local\hermes\node;%PATH%"
%SystemRoot%\System32\netstat.exe -an | %SystemRoot%\System32\findstr.exe /C:":5050" | %SystemRoot%\System32\findstr.exe /C:"LISTENING" >nul
if not errorlevel 1 (
  echo [launcher] %DATE% %TIME% :5050 already listening - exit >> "C:\Users\Trackerteer\cloud-dj\logs\cloud-dj.log"
  exit /b 0
)
echo [launcher] %DATE% %TIME% starting app >> "C:\Users\Trackerteer\cloud-dj\logs\cloud-dj.log"
".venv\Scripts\python.exe" app.py >> "C:\Users\Trackerteer\cloud-dj\logs\cloud-dj.log" 2>&1