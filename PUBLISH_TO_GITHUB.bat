@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title SkillsHub - Publish to GitHub

cls
echo ================================================================
echo       SkillsHub - Publish this project to your GitHub repo
echo ================================================================
echo.
echo Target: https://github.com/ujjawalkaushik1110/skillhub
echo.
echo This will check prerequisites, validate the project, prepare Git,
echo update the GitHub repository description/topics, and push the files.
echo It will NOT force-push or delete remote history.
echo.

where powershell.exe >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Windows PowerShell was not found.
  echo Please use Windows 10/11 with Windows PowerShell 5.1 or newer.
  pause
  exit /b 1
)

if not exist "%~dp0scripts\publish_to_github.ps1" (
  echo [ERROR] Missing scripts\publish_to_github.ps1.
  echo Extract the complete SkillsHub ZIP again and retry.
  pause
  exit /b 1
)

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\publish_to_github.ps1" %*
set "RC=%ERRORLEVEL%"

echo.
if "%RC%"=="0" (
  echo [SUCCESS] SkillsHub publishing process completed.
) else (
  echo [FAILED] Publishing stopped with exit code %RC%.
  echo Read the error and recovery instructions above. No force-push was used.
)
echo.
pause
exit /b %RC%
