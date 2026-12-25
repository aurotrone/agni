@echo off
REM ###########################################################################
REM # Validate all libraries
REM # Usage: scripts\validate.bat
REM ###########################################################################

SETLOCAL ENABLEDELAYEDEXPANSION

REM Get current directory
SET "CURR_DIR=%~dp0"
SET "REPO_ROOT=%CURR_DIR%\.."
SET "AGNI_DIR=%REPO_ROOT%\libs\agni"
SET "AGNI_INFRA_DIR=%REPO_ROOT%\libs\agni_infra"
SET "COOKBOOK_DIR=%REPO_ROOT%\cookbook"

REM Function to print headings
CALL :print_heading "Validating all libraries"

REM Check if directories exist
IF NOT EXIST "%AGNI_DIR%" (
    ECHO [ERROR] AGNI_DIR: %AGNI_DIR% does not exist
    EXIT /B 1
)

IF NOT EXIST "%AGNI_INFRA_DIR%" (
    ECHO [ERROR] AGNI_INFRA_DIR: %AGNI_INFRA_DIR% does not exist
    EXIT /B 1
)

REM Validate all libraries
SET AGNI_VALIDATE="%AGNI_DIR%\scripts\validate.bat"
IF EXIST %AGNI_VALIDATE% (
    ECHO [INFO] Running %AGNI_VALIDATE%
    CALL %AGNI_VALIDATE%
    IF %ERRORLEVEL% NEQ 0 (
        ECHO [ERROR] %AGNI_VALIDATE% failed with exit code %ERRORLEVEL%
        EXIT /B %ERRORLEVEL%
    )
) ELSE (
    ECHO [WARNING] %AGNI_VALIDATE% does not exist, skipping
)

SET AGNI_INFRA_VALIDATE="%AGNI_INFRA_DIR%\scripts\validate.bat"
IF EXIST %AGNI_INFRA_VALIDATE% (
    ECHO [INFO] Running %AGNI_INFRA_VALIDATE%
    CALL %AGNI_INFRA_VALIDATE%
    IF %ERRORLEVEL% NEQ 0 (
        ECHO [ERROR] %AGNI_INFRA_VALIDATE% failed with exit code %ERRORLEVEL%
        EXIT /B %ERRORLEVEL%
    )
) ELSE (
    ECHO [WARNING] %AGNI_INFRA_VALIDATE% does not exist, skipping
)

SET AGNI_AWS_VALIDATE="%AGNI_AWS_DIR%\scripts\validate.bat"
IF EXIST %AGNI_AWS_VALIDATE% (
    ECHO [INFO] Running %AGNI_AWS_VALIDATE%
    CALL %AGNI_AWS_VALIDATE%
    IF %ERRORLEVEL% NEQ 0 (
        ECHO [ERROR] %AGNI_AWS_VALIDATE% failed with exit code %ERRORLEVEL%
        EXIT /B %ERRORLEVEL%
    )
) ELSE (
    ECHO [WARNING] %AGNI_AWS_VALIDATE% does not exist, skipping
@REM )

@REM SET COOKBOOK_VALIDATE="%COOKBOOK_DIR%\scripts\validate.bat"
@REM IF EXIST %COOKBOOK_VALIDATE% (
@REM     ECHO [INFO] Running %COOKBOOK_VALIDATE%
@REM     CALL %COOKBOOK_VALIDATE%
@REM ) ELSE (
@REM     ECHO [WARNING] %COOKBOOK_VALIDATE% does not exist, skipping
@REM )

ECHO [INFO] All validations complete.
EXIT /B 0

REM Function to print headings
:print_heading
ECHO.
ECHO ##################################################
ECHO # %1
ECHO ##################################################
ECHO.
EXIT /B
