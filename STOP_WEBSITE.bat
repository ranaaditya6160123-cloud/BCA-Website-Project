@echo off
title Dream Car Store - Stopper
color 0C
cls
echo ======================================================================
echo                  STOPPING DREAM CAR STORE SERVERS
echo ======================================================================
echo.
echo  Stopping background Node and Vite servers...
taskkill /F /FI "WINDOWTITLE eq DreamCar-AdminBackend*" /T >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq DreamCar-ClientBackend*" /T >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq DreamCar-AdminFrontend*" /T >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq DreamCar-ClientFrontend*" /T >nul 2>&1

echo.
echo  [+] All Dream Car Store servers have been stopped.
echo ======================================================================
echo.
pause
