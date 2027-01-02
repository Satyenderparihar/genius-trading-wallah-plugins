@echo off
set PLUGIN_DIR=%USERPROFILE%\.gemini\config\plugins\GTW-youtube-plugin
if not exist "%PLUGIN_DIR%" mkdir "%PLUGIN_DIR%"
xcopy /E /I /Y "%~dp0skills" "%PLUGIN_DIR%\skills" >nul
xcopy /E /I /Y "%~dp0rules" "%PLUGIN_DIR%\rules" >nul
copy /Y "%~dp0plugin.json" "%PLUGIN_DIR%\plugin.json" >nul
echo Installed GTW-youtube-plugin to %PLUGIN_DIR%
pause
