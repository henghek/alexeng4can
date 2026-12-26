@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  py -3 serve.py
  goto end
)
where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  python serve.py
  goto end
)
echo Python 3 is not installed or not on PATH.
echo See README_RU.md or publish index.html on GitHub Pages.
:end
pause
