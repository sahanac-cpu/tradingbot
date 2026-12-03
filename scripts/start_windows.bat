@echo off
rem Runs the trading bot on Windows and restarts it automatically if it ever stops.
rem Double-click this file, or put a shortcut to it in your Startup folder (Win+R, shell:startup).
cd /d "%~dp0.."
:loop
python -m bot.run --broker alpaca --aggressive
echo Bot stopped - restarting in 30 seconds (close this window to stop it for good)
timeout /t 30 /nobreak >nul
goto loop
