@echo off
echo Installing video-making-plugin-GTW...
mkdir "%USERPROFILE%\.gemini\config\plugins\video-making-plugin-GTW" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\video-making-plugin-GTW\" >nul
echo Done!
