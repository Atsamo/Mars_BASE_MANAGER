@echo off
REM Compile the C engine into build\sim_core.dll (needs gcc in PATH)
if not exist build mkdir build
gcc -O2 -Wall -std=c99 -shared -static-libgcc -o build\sim_core.dll csrc\sim_core.c
if errorlevel 1 (
    echo.
    echo BUILD FAILED: read the first error message above, fix it, try again.
    exit /b 1
)
echo BUILD OK: build\sim_core.dll
