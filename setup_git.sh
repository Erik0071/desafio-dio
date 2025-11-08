#!/bin/bash
# Script auxiliar para inicializar git e configurar remote (execute na pasta do projeto)
git init
git add .
git commit -m "chore: inicializa projeto FastAPI com estrutura base"
git remote add origin https://github.com/Erik0071/desafio-dio.git
git branch -M main
echo "Remote 'origin' configurado para https://github.com/Erik0071/desafio-dio.git"
echo "Use: git push -u origin main"
