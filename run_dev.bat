@echo off
chcp 65001 >nul
title Farmacia - Servidor de Desarrollo
echo ============================================
echo  Farmacia Integracion del Norte - DEV MODE
echo ============================================
echo.
echo [1/3] Verificando dependencias Python...
pip install flask flask-cors --quiet 2>nul
echo [2/3] Iniciando backend (Flask + SQLite)...
start "Farmacia-Backend" cmd /c "cd /d %~dp0backend && python app.py"
echo [3/3] Abriendo frontend en navegador...
timeout /t 4 /nobreak >nul
start "" "http://localhost:5000"
echo.
echo ============================================
echo  Backend:  http://localhost:5000
echo  Frontend: http://localhost:5000
echo  Login:    Admin Principal / farmacia123
echo ============================================
echo.
echo Presiona Ctrl+C en la ventana del backend para detener.
pause
