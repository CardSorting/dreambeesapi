@echo off
echo DreamBees Ultra Diffuser - Example Runner
echo ========================================

echo.
echo Available examples:
echo 1. Basic Usage
echo 2. Quality-First Mode
echo 3. Emergency Mode
echo 4. Command Line Interface
echo.

set /p choice="Select example (1-4): "

if "%choice%"=="1" (
    echo Running Basic Usage Example...
    cd src
    python ..\examples\basic_usage.py
) else if "%choice%"=="2" (
    echo Running Quality-First Example...
    cd src
    python ..\examples\quality_first_example.py
) else if "%choice%"=="3" (
    echo Running Emergency Mode Example...
    cd src
    python ..\examples\emergency_mode_example.py
) else if "%choice%"=="4" (
    echo Running Command Line Interface...
    cd src
    python final_working_diffuser.py --help
) else (
    echo Invalid choice. Please run the script again.
)

pause
