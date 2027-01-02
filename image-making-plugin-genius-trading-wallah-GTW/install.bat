@echo off
echo Installing image-making-plugin-genius-trading-wallah-GTW...
mkdir "%USERPROFILE%\.gemini\config\plugins\image-making-plugin-genius-trading-wallah-GTW" 2>nul
xcopy /E /I /Y "%~dp0*" "%USERPROFILE%\.gemini\config\plugins\image-making-plugin-genius-trading-wallah-GTW\" >nul
echo Done!
