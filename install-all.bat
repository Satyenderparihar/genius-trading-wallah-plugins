@echo off
setlocal enabledelayedexpansion
echo ===================================================
echo  Genius Trading Wallah - All 9 Plugins Installer
echo ===================================================
set "DEST=%USERPROFILE%\.gemini\config\plugins"
if not exist "%DEST%" mkdir "%DEST%"

for /d %%D in (*-plugin*) do (
    if exist "%%D\manifest.json" (
        echo [Installing] %%D ...
        xcopy /E /I /Y /Q "%%D" "%DEST%\%%D\" >nul
    )
)

echo.
echo [OK] All plugins installed/updated in: %DEST%
pause
