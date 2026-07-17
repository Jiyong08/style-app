@echo off
chcp 65001 > nul
echo ==================================================
echo   SDGs Style Analyzer (문체앱) - Setup Environment
echo ==================================================
echo.
echo [1/2] Upgrading pip...
python -m pip install --upgrade pip
echo.
echo [2/2] Installing required libraries from requirements.txt...
pip install -r requirements.txt
echo.
echo ==================================================
echo   Setup completed successfully!
echo   Please run 'run.bat' to start the application.
echo ==================================================
pause
