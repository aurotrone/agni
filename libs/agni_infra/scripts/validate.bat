@echo off
REM ###########################################################################
REM # Validate the agni_aws library using ruff and mypy
REM # Usage: libs\infra\agni_aws\scripts\validate.bat
REM ###########################################################################

SETLOCAL ENABLEDELAYEDEXPANSION

REM Get current directory
SET "CURR_DIR=%~dp0"
SET "AGNI_INFRA_DIR=%CURR_DIR%\.."

ECHO.
ECHO ##################################################
ECHO # Validating agni_infra
ECHO ##################################################
ECHO.

REM Check if ruff and mypy are installed
python -c "import ruff" 2>nul
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] ruff is not installed. Please install it with: pip install ruff
    EXIT /B 1
)

python -c "import mypy" 2>nul
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] mypy is not installed. Please install it with: pip install mypy
    EXIT /B 1
)

ECHO.
ECHO ##################################################
ECHO # Running: ruff check %AGNI_INFRA_DIR%
ECHO ##################################################
ECHO.

python -m ruff check "%AGNI_INFRA_DIR%"
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] ruff check failed with exit code %ERRORLEVEL%
    EXIT /B %ERRORLEVEL%
)

ECHO.
ECHO ##################################################
ECHO # Running: mypy %AGNI_INFRA_DIR% --config-file %AGNI_INFRA_DIR%\pyproject.toml
ECHO ##################################################
ECHO.

python -m mypy "%AGNI_INFRA_DIR%" --config-file "%AGNI_INFRA_DIR%\pyproject.toml"
IF %ERRORLEVEL% NEQ 0 (
    ECHO [ERROR] mypy validation failed with exit code %ERRORLEVEL%
    EXIT /B %ERRORLEVEL%
)

ECHO [INFO] agni_infra validation complete.
EXIT /B 0
