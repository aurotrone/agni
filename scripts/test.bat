@echo off
REM ###########################################################################
REM # Run tests for agni library
REM # Usage: scripts\test.bat
REM ###########################################################################

SETLOCAL ENABLEDELAYEDEXPANSION

REM Get current directory
SET "CURR_DIR=%~dp0"
SET "REPO_ROOT=%CURR_DIR%\.."
SET "AGNI_DIR=%REPO_ROOT%\libs\agni"

REM Function to print headings
CALL :print_heading "Running tests for agni library"

REM Check if agni directory exists
IF NOT EXIST "%AGNI_DIR%" (
    ECHO [ERROR] AGNI_DIR: %AGNI_DIR% does not exist
    EXIT /B 1
)

REM Run tests for agni library
SET AGNI_TEST=%AGNI_DIR%\scripts\test.bat
IF EXIST "%AGNI_TEST%" (
    ECHO [INFO] Running %AGNI_TEST%
    CALL "%AGNI_TEST%"
    IF %ERRORLEVEL% NEQ 0 (
        ECHO [ERROR] %AGNI_TEST% failed with exit code %ERRORLEVEL%
        EXIT /B %ERRORLEVEL%
    )
) ELSE (
    ECHO [ERROR] %AGNI_TEST% does not exist
    EXIT /B 1
)

IF %ERRORLEVEL% EQU 0 (
    ECHO [INFO] All tests completed successfully
)
GOTO :EOF

REM Helper functions
:print_horizontal_line
ECHO ------------------------------------------------------------
EXIT /B

:print_heading
CALL :print_horizontal_line
ECHO -*- %~1
CALL :print_horizontal_line
EXIT /B

:print_info
ECHO -*- %~1
EXIT /B
