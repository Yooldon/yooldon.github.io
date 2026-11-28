@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo  ==============================================
echo   Local preview
echo.
echo   Open:     http://localhost:5173
echo   Publish:  double-click  2-publish.cmd
echo   Stop:     Ctrl+C, or close this window
echo  ==============================================
echo.
call pnpm dev
echo.
echo  Preview stopped. Press any key to close...
pause >nul
