
@echo off
setlocal

REM Move to the directory containing this batch file.
cd /d "%~dp0"

echo ==========================================
echo          AFFINE CIPHER EXE BUILDER
echo ==========================================
echo.

echo Checking PyInstaller...

py -m pip install pyinstaller

if errorlevel 1 goto error

echo.
echo Building AffineCipher.exe...
echo.

py -m PyInstaller --onefile --console --clean --name AffineCipher main.py

if errorlevel 1 goto error

echo.
echo ==========================================
echo BUILD SUCCESSFUL!
echo ==========================================
echo.
echo Executable location:
echo %~dp0dist\AffineCipher.exe
echo.

pause
exit /b 0

:error

echo.
echo BUILD FAILED!
echo Check the error messages above.
echo.

pause
exit /b 1
