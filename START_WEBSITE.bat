@echo off
title Dream Car Store - Launcher
color 0B
cls
echo ======================================================================
echo                  DREAM CAR STORE - WEB SYSTEM LAUNCHER
echo ======================================================================
echo.
echo  Starting Dream Car Store application services...
echo.

REM Set project directory
set "PROJECT_DIR=%~dp0"
if not exist "%PROJECT_DIR%admin" (
    set "PROJECT_DIR=C:\Users\Keyur\Desktop\Awd_project\"
)

echo  [1/4] Starting Admin Backend (Port 5000)...
start "DreamCar-AdminBackend" /min cmd /c "cd /d "%PROJECT_DIR%admin" && node src/server.cjs"

echo  [2/4] Starting Client Backend (Port 4500)...
start "DreamCar-ClientBackend" /min cmd /c "cd /d "%PROJECT_DIR%client" && node src/server.cjs"

echo  [3/4] Starting Admin Management Portal (Port 5173)...
start "DreamCar-AdminFrontend" /min cmd /c "cd /d "%PROJECT_DIR%admin" && npx vite --port 5173 --host"

echo  [4/4] Starting Customer Showroom Portal (Port 5174)...
start "DreamCar-ClientFrontend" /min cmd /c "cd /d "%PROJECT_DIR%client" && npx vite --port 5174 --host"

echo.
echo  Waiting 3 seconds for servers to initialize...
timeout /t 3 /nobreak >nul

echo.
echo  Opening Web Application Portals in Browser...
echo  - Customer Showroom: http://localhost:5174
echo  - Admin Management:  http://localhost:5173
echo.
start http://localhost:5174
start http://localhost:5173

echo ======================================================================
echo                 WEBSITE OPENED SUCCESSFULLY!
echo ======================================================================
echo.
echo  PORTAL DETAILS FOR EVALUATION:
echo  -------------------------------------------------------------
echo  1. CUSTOMER PORTAL : http://localhost:5174
echo     - Browse 6 clean vehicle models
echo     - Search & filter by price / name
echo     - Add to cart & checkout order
echo.
echo  2. ADMIN PORTAL    : http://localhost:5173
echo     - Manage car catalog (Add/Edit/Delete)
echo     - View customer orders & status
echo  -------------------------------------------------------------
echo.
echo  NOTE: Keep this window open while using the website.
echo  To stop all servers when finished, run STOP_WEBSITE.bat
echo.
pause
