@echo off
echo Installing canva-plugin-GTW...
mkdir "%USERPROFILE%\.gemini\config\plugins\canva-plugin-GTW" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\canva-plugin-GTW\" >nul
echo Done!
