@echo off
chcp 65001 >nul
setlocal

set "DB_NAME=tourist_booking_db"
set "DB_USER=root"
set "BUNDLE_DIR=clone_bundle"
set "SQL_FILE=%BUNDLE_DIR%\tourist_booking_db_full.sql"
set "MEDIA_DST=tourist_booking_system\media"

echo ========================================
echo Tourist Booking System - Import Full Clone
echo ========================================
echo.

where mysql >nul 2>nul
if errorlevel 1 (
    echo Error: mysql was not found in PATH.
    pause
    exit /b 1
)

if not exist "%SQL_FILE%" (
    echo Error: %SQL_FILE% was not found.
    echo Copy the clone bundle from the source machine first.
    pause
    exit /b 1
)

if not exist "requirements.txt" (
    echo Error: requirements.txt was not found.
    pause
    exit /b 1
)

if not exist "tourist_booking_system\manage.py" (
    echo Error: tourist_booking_system\manage.py was not found.
    pause
    exit /b 1
)

echo [1/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: dependency installation failed.
    pause
    exit /b 1
)

echo [2/5] Importing full database...
echo MySQL will ask for the password.
mysql -u %DB_USER% -p -e "DROP DATABASE IF EXISTS %DB_NAME%; CREATE DATABASE %DB_NAME% CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
if errorlevel 1 (
    echo Error: database creation failed.
    pause
    exit /b 1
)

mysql -u %DB_USER% -p %DB_NAME% < "%SQL_FILE%"
if errorlevel 1 (
    echo Error: database import failed.
    pause
    exit /b 1
)

echo [3/5] Restoring media files...
if exist "%BUNDLE_DIR%\media" (
    if not exist "%MEDIA_DST%" mkdir "%MEDIA_DST%"
    xcopy "%BUNDLE_DIR%\media" "%MEDIA_DST%" /E /I /Y >nul
) else (
    echo Note: media directory was not found in the bundle, skipped.
)

echo [4/5] Running Django migrate...
cd tourist_booking_system
python manage.py migrate
if errorlevel 1 (
    echo Error: migrate failed. Check settings.py and database access.
    pause
    exit /b 1
)

echo [5/5] Starting the project...
echo Update ALLOWED_HOSTS in tourist_booking_system\tourist_booking_system\settings.py if remote access is needed.
python manage.py runserver 0.0.0.0:8000
pause
