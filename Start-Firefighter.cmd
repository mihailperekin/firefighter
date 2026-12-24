@echo off
setlocal
cd /d "%~dp0"
set "PATH=%LOCALAPPDATA%\Programs\DockerDesktop\resources\bin;%PATH%"
docker info >nul 2>&1 || docker desktop start
docker compose up -d --build || goto fail
echo Waiting for the local model and web server...
for /l %%i in (1,1,900) do (
 curl.exe --max-time 3 -fs http://127.0.0.1:8000/firefighter/ >nul && goto open
 timeout /t 2 /nobreak >nul
)
:fail
docker compose logs --tail 12
pause
exit /b 1
:open
start "" http://127.0.0.1:8000/firefighter/
