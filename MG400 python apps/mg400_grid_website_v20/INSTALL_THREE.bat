@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0INSTALL_THREE.ps1"
if errorlevel 1 echo Installation failed. Canvas fallback remains available.
pause
