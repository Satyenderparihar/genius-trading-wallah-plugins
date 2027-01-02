@echo off
echo Installing GTW-instagram-plugin...
mkdir "%USERPROFILE%\.gemini\config\plugins\GTW-instagram-plugin" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\GTW-instagram-plugin\" >nul
echo Done!
