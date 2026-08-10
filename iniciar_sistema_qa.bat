@echo off
setlocal
cd /d "%~dp0"

set "APP_URL=http://localhost:8000"

if not exist ".venv\Scripts\python.exe" (
    echo ERRO: ambiente Python nao encontrado em .venv.
    echo Execute a instalacao das dependencias antes de iniciar o sistema.
    echo.
    pause
    exit /b 1
)

curl.exe --silent --fail --max-time 2 "http://127.0.0.1:8000/api/health" >nul 2>&1

if not errorlevel 1 (
    echo Sistema QA ja esta em execucao.
    echo Acesse: %APP_URL%
    echo.
    pause
    exit /b 0
)

echo Iniciando Sistema QA...
echo Acesse: %APP_URL%
echo.
echo Para parar o sistema, feche esta janela.
echo.

".venv\Scripts\python.exe" run.py

if errorlevel 1 (
    echo.
    echo ERRO: nao foi possivel iniciar o Sistema QA.
    echo Verifique a mensagem acima.
    pause
    exit /b 1
)
