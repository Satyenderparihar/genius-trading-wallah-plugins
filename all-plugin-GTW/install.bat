@echo off
setlocal
set "TARGET=%USERPROFILE%\.gemini\config\plugins\all-plugin-GTW"
echo Installing all-plugin-GTW to "%TARGET%"...
if not exist "%TARGET%" mkdir "%TARGET%"
xcopy /E /I /Y "%~dp0*" "%TARGET%\" >nul
echo Done! Plugin installed successfully.
pause
