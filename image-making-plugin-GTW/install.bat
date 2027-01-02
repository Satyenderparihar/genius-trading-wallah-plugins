@echo off
echo Installing image-making-plugin-GTW...
mkdir "%USERPROFILE%\.gemini\config\plugins\image-making-plugin-GTW" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\image-making-plugin-GTW\" >nul
echo Done!
