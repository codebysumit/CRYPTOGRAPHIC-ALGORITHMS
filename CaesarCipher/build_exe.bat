@echo off
setlocal
cd /d "%~dp0"

REM Prefer the Windows Python launcher; fall back to the python command.
where py >nul 2>&1
if not errorlevel 1 (
    set "PYTHON_CMD=py"
) else (
    set "PYTHON_CMD=python"
)

echo Installing PyInstaller (only needed for building the EXE)...
%PYTHON_CMD% -m pip install pyinstaller
if errorlevel 1 (
    echo.
    echo PyInstaller installation failed. Check that Python and pip are installed.
    pause
    exit /b 1
)

echo.
echo Building CaesarCipher.exe...
%PYTHON_CMD% -m PyInstaller --onefile --console --clean --name CaesarCipher main.py
if errorlevel 1 (
    echo.
    echo Build failed. Read the error above.
    pause
    exit /b 1
)

echo.
echo Build complete. Your EXE is in the dist folder:
echo %CD%\dist\CaesarCipher.exe
pause
