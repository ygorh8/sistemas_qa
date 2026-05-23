@echo off
cd /d "%~dp0"

echo Preparando versionamento do Sistema QA...
echo.

git config --global --add safe.directory C:/Users/ygor.oliveira/PycharmProjects/sistemas_qa

git remote set-url origin https://github.com/ygorh8/sistemas_qa.git 2>nul
if errorlevel 1 git remote add origin https://github.com/ygorh8/sistemas_qa.git

git add .
git commit -m "Versao inicial do Sistema QA"
git branch -M main
git push -u origin main

echo.
echo Processo finalizado.
pause
