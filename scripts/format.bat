@echo off
REM ###########################################################################
REM # Format all libraries
REM # Usage: scripts\format.bat
REM ###########################################################################

SETLOCAL ENABLEDELAYEDEXPANSION

REM Get current directory
SET "CURR_DIR=%~dp0"
SET "REPO_ROOT=%CURR_DIR%\.."
SET "AGNI_DIR=%REPO_ROOT%\libs\agni"
SET "AGNI_INFRA_DIR=%REPO_ROOT%\libs\agni_infra"
SET "COOKBOOK_DIR=%REPO_ROOT%\cookbook"

REM Function to print headings
CALL :print_heading "Formatting all libraries"

REM Check if directories exist
IF NOT EXIST "%AGNI_DIR%" (
    ECHO [ERROR] AGNI_DIR: %AGNI_DIR% does not exist
    EXIT /B 1
)

IF NOT EXIST "%AGNI_INFRA_DIR%" (
    ECHO [ERROR] AGNI_INFRA_DIR: %AGNI_INFRA_DIR% does not exist
    EXIT /B 1
)

IF NOT EXIST "%COOKBOOK_DIR%" (
    ECHO [ERROR] COOKBOOK_DIR: %COOKBOOK_DIR% does not exist
    EXIT /B 1
)

SET AGNI_FORMAT="%AGNI_DIR%\scripts\format.bat"
IF EXIST %AGNI_FORMAT% (
    ECHO [INFO] Running %AGNI_FORMAT%
    CALL %AGNI_FORMAT%
) ELSE (
    ECHO [WARNING] %AGNI_FORMAT% does not exist, skipping
)

SET AGNI_INFRA_FORMAT="%AGNI_INFRA_DIR%\scripts\format.bat"
IF EXIST %AGNI_INFRA_FORMAT% (
    ECHO [INFO] Running %AGNI_INFRA_FORMAT%
    CALL %AGNI_INFRA_FORMAT%
) ELSE (
    ECHO [WARNING] %AGNI_INFRA_FORMAT% does not exist, skipping
)

SET COOKBOOK_FORMAT="%COOKBOOK_DIR%\scripts\format.bat"
IF EXIST %COOKBOOK_FORMAT% (
    ECHO [INFO] Running %COOKBOOK_FORMAT%
    CALL %COOKBOOK_FORMAT%
) ELSE (
    ECHO [WARNING] %COOKBOOK_FORMAT% does not exist, skipping
)

ECHO [INFO] All formatting complete.
EXIT /B

REM Function to print headings
:print_heading
ECHO.
ECHO ##################################################
ECHO # %1
ECHO ##################################################
ECHO.
EXIT /B
