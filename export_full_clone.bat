@echo off
chcp 65001 >nul
setlocal

set "DB_NAME=tourist_booking_db"
set "DB_USER=root"
set "BUNDLE_DIR=clone_bundle"
set "MEDIA_SRC=tourist_booking_system\media"
set "PROJECT_SRC=tourist_booking_system"

echo ========================================
echo Tourist Booking System - Export Full Clone
echo ========================================
echo.

where mysqldump >nul 2>nul
if errorlevel 1 (
    echo Error: mysqldump was not found in PATH.
    pause
    exit /b 1
)

if not exist "%PROJECT_SRC%\manage.py" (
    echo Error: tourist_booking_system\manage.py was not found.
    pause
    exit /b 1
)

if exist "%BUNDLE_DIR%" (
    echo Removing old bundle: %BUNDLE_DIR%
    rmdir /s /q "%BUNDLE_DIR%"
)

mkdir "%BUNDLE_DIR%"
mkdir "%BUNDLE_DIR%\media"

echo [1/3] Exporting full database...
echo MySQL will ask for the password.
mysqldump -u %DB_USER% -p --default-character-set=utf8mb4 --single-transaction --triggers %DB_NAME% > "%BUNDLE_DIR%\tourist_booking_db_full.sql"
if errorlevel 1 (
    echo Error: database export failed.
    pause
    exit /b 1
)

echo [2/3] Copying media files...
if exist "%MEDIA_SRC%" (
    xcopy "%MEDIA_SRC%" "%BUNDLE_DIR%\media" /E /I /Y >nul
) else (
    echo Note: media directory not found, skipped.
)

echo [3/3] Writing bundle notes...
(
    echo Bundle contents:
    echo 1. tourist_booking_db_full.sql  full database dump
    echo 2. media\                      media files
    echo.
    echo Target machine also needs:
    echo 1. the full project source directory
    echo 2. Python dependencies: pip install -r requirements.txt
    echo 3. after import: cd tourist_booking_system ^&^& python manage.py migrate
    echo 4. update ALLOWED_HOSTS in settings.py if remote access is needed
) > "%BUNDLE_DIR%\README.txt"

echo.
echo Bundle created: %CD%\%BUNDLE_DIR%
echo Copy all of the following to the target machine:
echo - the full current project directory
echo - %BUNDLE_DIR%\tourist_booking_db_full.sql
echo - %BUNDLE_DIR%\media\
echo.
pause
