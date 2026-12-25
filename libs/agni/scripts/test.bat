@echo off
REM ###########################################################################
REM # Run tests for the agni library
REM # Usage: libs\agni\scripts\test.bat
REM ###########################################################################

SET "CURR_DIR=%~dp0"
SET "AGNI_DIR=%CURR_DIR%\.."

ECHO ------------------------------------------------------------
ECHO -*- Running tests for agni
ECHO ------------------------------------------------------------

ECHO ------------------------------------------------------------
ECHO -*- Running: pytest %AGNI_DIR% with coverage
ECHO ------------------------------------------------------------

pytest "%AGNI_DIR%\tests\unit" ^
    --cov="agni" ^
    --cov-report=term-missing ^
    --cov-report=html ^
    --continue-on-collection-errors ^
    --disable-warnings ^
    --maxfail=0