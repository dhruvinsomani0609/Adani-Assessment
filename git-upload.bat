@echo off
REM Quick Git Upload Script for Windows
REM Run this script to upload your project to GitHub

echo =========================================
echo GitHub Upload - Quick Start
echo =========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo X Git is not installed. Please install Git first:
    echo    https://git-scm.com/downloads
    pause
    exit /b 1
)

echo [OK] Git is installed
echo.

REM Check if already initialized
if not exist ".git" (
    echo Initializing Git repository...
    git init
    echo [OK] Git initialized
) else (
    echo [OK] Git already initialized
)

echo.
echo Adding files to Git...
git add .

echo.
echo Files to be committed:
git status --short

echo.
echo Creating commit...
git commit -m "Initial commit: PDF Q&A System with Gemini API"

echo.
echo =========================================
echo Next Steps:
echo =========================================
echo.
echo 1. Create a repository on GitHub:
echo    https://github.com/new
echo.
echo 2. Run this command (replace YOUR_USERNAME and REPO_NAME):
echo    git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
echo.
echo 3. Push to GitHub:
echo    git branch -M main
echo    git push -u origin main
echo.
echo =========================================
echo.
pause
