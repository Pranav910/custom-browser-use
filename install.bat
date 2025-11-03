@echo off
echo ========================================
echo Android Browser Use - Installation
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install Python dependencies
    echo Please check your Python installation and try again
    pause
    exit /b 1
)

echo.
echo Step 2: Installing Playwright browsers...
echo.
playwright install chromium
if errorlevel 1 (
    echo [ERROR] Failed to install Playwright browsers
    echo Please check your installation and try again
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✅ Installation Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Connect your Android device via USB
echo 2. Enable USB debugging in Developer Options
echo 3. Set your API key (at least one):
echo    - Windows (PowerShell): $env:ANTHROPIC_API_KEY="your-key"
echo    - Windows (CMD): set ANTHROPIC_API_KEY=your-key
echo 4. Run: start_server.bat
echo.
echo For detailed setup instructions, see SETUP.md
echo.
pause
