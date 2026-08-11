@echo off
echo ================================================
echo   AI Threat Defense System - Auto Setup
echo ================================================

echo.
echo [1/5] Checking Python...
python --version
if errorlevel 1 (
    echo.
    echo Python not found!
    echo Opening Python download page...
    start https://www.python.org/downloads/
    echo.
    echo Please install Python 3.10 or newer.
    echo Make sure to tick "Add Python to PATH" during installation.
    echo Then run this setup.bat again.
    pause
    exit /b
)

echo.
echo [2/5] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

echo.
echo [3/5] Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [4/5] Checking Ollama...
where ollama >nul 2>&1
if %errorlevel% == 0 (
    echo Ollama already installed!
    echo Pulling llama3.2 model - this may take a few minutes...
    ollama pull llama3.2
) else (
    echo Ollama not found. Downloading installer...
    curl -L https://ollama.com/download/OllamaSetup.exe -o OllamaSetup.exe
    echo Installing Ollama...
    start /wait OllamaSetup.exe /silent
    del OllamaSetup.exe
    echo Ollama installed! Pulling llama3.2 model...
    ollama pull llama3.2
)

echo.
echo [5/5] Setting up .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created successfully.
) else (
    echo .env already exists, skipping...
)

echo.
echo ================================================
echo   Setup Complete!
echo   Now run: run.bat to start the system
echo   In a second window run: python fake_attack.py
echo   Then open: http://localhost:8888
echo ================================================
pause
