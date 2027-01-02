@echo off
echo Installing GTW-video-making-plugin...
mkdir "%USERPROFILE%\.gemini\config\plugins\GTW-video-making-plugin" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\GTW-video-making-plugin\" >nul
echo Done!
