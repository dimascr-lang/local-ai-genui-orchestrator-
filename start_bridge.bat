@echo off
chcp 65001 > nul
set PYTHONUTF8=1

echo [СИСТЕМА]: Безопасная очистка игрового порта 8000 (ComfyUI не пострадает)...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do taskkill /f /pid %%a > nul 2>&1

echo [СИСТЕМА]: Запуск Chrome Kiosk для 45-дюймового ТВ...
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --kiosk http://127.0.0.1:8000

echo [СИСТЕМА]: Запуск игрового сервера Crystal RPG...
echo ----------------==================================----------------
uvicorn app:app --host 127.0.0.1 --port 8000 --reload

pause
