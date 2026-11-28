@echo off
title PostgreSQL Database Server (:5432)
color 0A
echo ===============================================================================
echo     STARTING POSTGRESQL DATABASE SERVER ON PORT 5432...
echo ===============================================================================
echo.
cd /d "E:\postgres sql\bin"
pg_ctl.exe start -D "E:\postgres sql\data"
echo.
echo ===============================================================================
echo     PostgreSQL Server has been started!
echo ===============================================================================
timeout /t 2 /nobreak >nul
pg_ctl.exe status -D "E:\postgres sql\data"
echo.
pause
