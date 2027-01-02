@echo off
echo Installing GTW-image-making-plugin...
mkdir "%USERPROFILE%\.gemini\config\plugins\GTW-image-making-plugin" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\GTW-image-making-plugin\" >nul
echo Done!
