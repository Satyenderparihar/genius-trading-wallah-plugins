@echo off
echo Installing instagram-plugin-GTW...
mkdir "%USERPROFILE%\.gemini\config\plugins\instagram-plugin-GTW" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\instagram-plugin-GTW\" >nul
echo Done!
