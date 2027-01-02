@echo off
setlocal
set "TARGET=%USERPROFILE%\.gemini\config\plugins\GTW-all-plugin"
echo Installing GTW-all-plugin to "%TARGET%"...
if not exist "%TARGET%" mkdir "%TARGET%"
xcopy /E /I /Y "%~dp0*" "%TARGET%\" >nul
echo Done! Plugin installed successfully.
pause
