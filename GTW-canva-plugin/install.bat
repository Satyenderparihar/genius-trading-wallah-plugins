@echo off
echo Installing GTW-canva-plugin...
mkdir "%USERPROFILE%\.gemini\config\plugins\GTW-canva-plugin" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\GTW-canva-plugin\" >nul
echo Done!
