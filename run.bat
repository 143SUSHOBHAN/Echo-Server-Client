@echo off
start /B python network.py
timeout /t 1 >nul
python clint.py