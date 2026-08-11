@echo off
echo ================================================
echo   AI Threat Defense System - Auto Setup
echo ================================================

echo.
echo [1/5] Checking Python...
python --version
if errorlevel 1 (
    echo Python not found. Please install Python 3.10+
    pause
    exit /b
)

echo.
echo [2/5] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

echo.
echo [3/5] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [4/5] Checking Ollama...
where ollama >nul 2>&1
if %errorlevel% == 0 (
    echo Ollama found. Pulling llama3.2:1b...
    ollama pull llama3.2:1b
) else (
    echo Ollama not found. Install from https://ollama.com
    echo Then run: ollama pull llama3.2:1b
)

echo.
echo [5/5] Setting up .env file...
if not exist .env (
    copy .env.example .env
    echo .env created. Add your API keys if needed.
) else (
    echo .env already exists, skipping...
)

echo.
echo ================================================
echo   Setup Complete!
echo   Run the system with: run.bat
echo ================================================
pause