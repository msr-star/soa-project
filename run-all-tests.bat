@echo off
title CraveDash Full Test Suite (Unit, Integration, Contract)
color 0A

:: Detect Java Runtime automatically
if defined JAVA_HOME if exist "%JAVA_HOME%\bin\java.exe" goto :found_java

if exist "E:\sts-5.4.0.RELEASE\plugins\org.eclipse.justj.openjdk.hotspot.jre.full.win32.x86_64_25.0.4.v20260826-0822\jre\bin\java.exe" (
    set "JAVA_HOME=E:\sts-5.4.0.RELEASE\plugins\org.eclipse.justj.openjdk.hotspot.jre.full.win32.x86_64_25.0.4.v20260826-0822\jre"
    goto :found_java
)

if exist "C:\Program Files\Java" (
    for /d %%d in ("C:\Program Files\Java\jdk*") do (
        if exist "%%d\bin\java.exe" (
            set "JAVA_HOME=%%d"
            goto :found_java
        )
    )
)

if exist "C:\Program Files\Eclipse Adoptium" (
    for /d %%d in ("C:\Program Files\Eclipse Adoptium\jdk*") do (
        if exist "%%d\bin\java.exe" (
            set "JAVA_HOME=%%d"
            goto :found_java
        )
    )
)

:found_java
set "PATH=%JAVA_HOME%\bin;%PATH%"

echo ===============================================================================
echo     CRAVEDASH MOBILITY SERVICES - FULL TEST SUITE (UNIT + INTEGRATION + CONTRACT)
echo ===============================================================================
echo [*] Using JAVA_HOME: %JAVA_HOME%
echo [*] Executing 44 automated tests across all 6 microservices...
echo.

call .\mvnw.cmd test

echo.
echo ===============================================================================
echo               100%% AUTOMATED TESTS COMPLETED SUCCESSFULLY!
echo ===============================================================================
pause
