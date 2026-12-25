@echo off
REM ###########################################################################
REM # Format the agni_aws library using ruff
REM # Usage: libs\infra\agni_aws\scripts\format.bat
REM ###########################################################################

SETLOCAL ENABLEDELAYEDEXPANSION

REM Get current directory
SET "CURR_DIR=%~dp0"
SET "AGNI_INFRA_DIR=%CURR_DIR%\.."

ECHO.
ECHO ##################################################
ECHO # Formatting agni_infra
ECHO ##################################################
ECHO.

REM Check if ruff is installed
python -c "import ruff" 2>nul
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] ruff is not installed. Please install it with: pip install ruff
    EXIT /B 1
)

ECHO.
ECHO ##################################################
ECHO # Running: ruff format %AGNI_INFRA_DIR%
ECHO ##################################################
ECHO.

python -m ruff format "%AGNI_INFRA_DIR%"

ECHO.
ECHO ##################################################
ECHO # Running: ruff check --select I --fix %AGNI_INFRA_DIR%
ECHO ##################################################
ECHO.

python -m ruff check --select I --fix "%AGNI_INFRA_DIR%"

ECHO [INFO] agni_infra formatting complete.
EXIT /B
