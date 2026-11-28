@echo off
title CraveDash Pre-Compiled Fast Launcher
color 0A

echo ===============================================================================
echo       CRAVEDASH MOBILITY SERVICES • FAST JAR LAUNCHER (NO MAVEN BUILD NEEDED)
echo ===============================================================================
echo.

:: Detect Java
if defined JAVA_HOME if exist "%JAVA_HOME%\bin\java.exe" goto :found_java

where java >nul 2>&1
if %errorlevel% equ 0 (
    set "JAVA_EXE=java"
    goto :run_services
)

if exist "E:\sts-5.4.0.RELEASE\plugins\org.eclipse.justj.openjdk.hotspot.jre.full.win32.x86_64_25.0.4.v20260826-0822\jre\bin\java.exe" (
    set "JAVA_EXE=E:\sts-5.4.0.RELEASE\plugins\org.eclipse.justj.openjdk.hotspot.jre.full.win32.x86_64_25.0.4.v20260826-0822\jre\bin\java.exe"
    goto :run_services
)

if exist "C:\Program Files\Java" (
    for /d %%d in ("C:\Program Files\Java\jdk*") do (
        if exist "%%d\bin\java.exe" (
            set "JAVA_EXE=%%d\bin\java.exe"
            goto :run_services
        )
    )
)

if exist "C:\Program Files\Eclipse Adoptium" (
    for /d %%d in ("C:\Program Files\Eclipse Adoptium\jdk*") do (
        if exist "%%d\bin\java.exe" (
            set "JAVA_EXE=%%d\bin\java.exe"
            goto :run_services
        )
    )
)

:found_java
set "JAVA_EXE=%JAVA_HOME%\bin\java.exe"

:run_services
echo [*] Using Java: %JAVA_EXE%
echo.
echo [1/6] Launching Eureka Discovery Server on port 8761...
start "CraveDash - Eureka Server (:8761)" "%JAVA_EXE%" -jar eureka-server\target\eureka-server-1.0.0.jar

echo [*] Waiting 8 seconds for Eureka to initialize...
timeout /t 8 /nobreak >nul

echo [2/6] Launching Auth Service on port 8081...
start "CraveDash - Auth Service (:8081)" "%JAVA_EXE%" -jar auth-service\target\auth-service-1.0.0.jar

echo [3/6] Launching Restaurant Service on port 8082...
start "CraveDash - Restaurant Service (:8082)" "%JAVA_EXE%" -jar restaurant-service\target\restaurant-service-1.0.0.jar

echo [4/6] Launching Payment Service on port 8084...
start "CraveDash - Payment Service (:8084)" "%JAVA_EXE%" -jar payment-service\target\payment-service-1.0.0.jar

echo [5/6] Launching Order Service on port 8083...
start "CraveDash - Order Service (:8083)" "%JAVA_EXE%" -jar order-service\target\order-service-1.0.0.jar

echo [6/6] Launching API Gateway on port 8080...
start "CraveDash - API Gateway (:8080)" "%JAVA_EXE%" -jar api-gateway\target\api-gateway-1.0.0.jar

echo.
echo ===============================================================================
echo  All 6 Microservices have been launched in separate console windows!
echo   - Eureka Dashboard:  http://localhost:8761
echo   - API Gateway Entry: http://localhost:8080
echo.
echo  Opening Eureka Dashboard and Web Portal...
echo ===============================================================================
timeout /t 3 /nobreak >nul
start http://localhost:8761
start frontend\index.html
pause
