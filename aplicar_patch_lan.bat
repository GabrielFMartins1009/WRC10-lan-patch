@echo off
REM Coloque este arquivo e o patch_wrc10.py na pasta do jogo (onde esta o WRC10.exe) e de dois cliques.
cd /d "%~dp0"
python patch_wrc10.py "%~dp0WRC10.exe" lan
pause
