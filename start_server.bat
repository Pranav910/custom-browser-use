@echo off
REM Start Android Browser Use API Server

echo ========================================
echo  Android Browser Use - Starting Server
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.10 or higher
    pause
    exit /b 1
)

REM Check if ADB is installed
adb version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] ADB is not installed or not in PATH
    echo Please install Android SDK Platform Tools
    echo.
)

REM Check for connected devices
echo Checking for Android devices...
adb devices
echo.

REM Check if API keys are set
if "%ANTHROPIC_API_KEY%"=="" if "%OPENAI_API_KEY%"=="" if "%GOOGLE_API_KEY%"=="" (
    echo [WARNING] No LLM API keys found in environment!
    echo Please set at least one:
    echo   set ANTHROPIC_API_KEY=your-key
    echo   set OPENAI_API_KEY=your-key
    echo   set GOOGLE_API_KEY=your-key
    echo.
)

REM Create static directory if it doesn't exist
if not exist "static" mkdir static

REM Start the server
echo Starting API server...
echo Web UI will be available at: http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

python api_server.py

pause
