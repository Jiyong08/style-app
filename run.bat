@echo off
chcp 65001 > nul
echo Starting SDGs Style Analyzer (문체앱)...
python main.py
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application crashed or python is not installed.
    echo Please make sure Python is installed and added to PATH.
    pause
)
