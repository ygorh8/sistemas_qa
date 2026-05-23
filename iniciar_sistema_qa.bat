@echo off
cd /d "%~dp0"

echo Iniciando Sistema QA...
echo Acesse: http://localhost:8501
echo.
echo Para parar o sistema, feche esta janela.
echo.

call ".venv\Scripts\activate.bat"
streamlit run app.py --server.port 8501
