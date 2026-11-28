@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo  ==============================================
echo   Publish to GitHub
echo   add + commit + push, live in about 1 minute
echo  ==============================================
echo.
set "MSG="
set /p MSG=Commit message (press Enter to use timestamp): 
if "%MSG%"=="" (
  call pnpm ship
) else (
  call pnpm ship "%MSG%"
)
echo.
echo  Press any key to close...
pause >nul
