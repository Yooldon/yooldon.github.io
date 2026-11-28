@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo  ==============================================
echo   Auto publish
echo   Watches docs/, commits and pushes 2 minutes
echo   after you stop typing.
echo   Keep this window open. Press Ctrl+C to stop.
echo  ==============================================
echo.
call pnpm watch:push
echo.
echo  Auto publish stopped. Press any key to close...
pause >nul
