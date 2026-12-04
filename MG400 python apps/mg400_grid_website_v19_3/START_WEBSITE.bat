@echo off
cd /d "%~dp0"
py -c "import flask, requests, cv2" >nul 2>&1
if errorlevel 1 (
  py -m pip install -r requirements.txt
  if errorlevel 1 goto failed
)
start "" /min cmd /c "timeout /t 3 /nobreak >nul & start http://localhost:8765"
py server.py
:failed
pause
