@echo off
chcp 65001 >nul
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
    python server.py
    goto end
)
where py >nul 2>nul
if %errorlevel%==0 (
    py server.py
    goto end
)
echo Python не найден. Установите Python с python.org (поставьте галочку "Add to PATH").
:end
pause