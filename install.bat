@echo off
chcp 65001 >nul
title HULLAR - Kurulum / Setup
cd /d "%~dp0"
color 0B

echo ============================================================
echo    HULLAR  -  KURULUM / SETUP
echo    (Cift tikladin, gerisini ben hallederim.)
echo ============================================================
echo.

REM ---------- 1) Python var mi? ----------
set "PY="
where py >nul 2>&1 && set "PY=py"
if not defined PY (
  where python >nul 2>&1 && set "PY=python"
)
if not defined PY (
  color 0C
  echo [X] Python bulunamadi!  /  Python not found!
  echo.
  echo  YAPMAN GEREKEN:
  echo   1^) Acilan siteden Python 3.10+ indir ve kur
  echo   2^) Kurarken EN ALTTAKI "Add python.exe to PATH" kutusunu ISARETLE
  echo   3^) Kurulum bitince bu install.bat'a tekrar cift tikla
  echo.
  start https://www.python.org/downloads/
  echo  (Python indirme sayfasi acildi)
  echo.
  pause
  exit /b 1
)
echo [OK] Python bulundu ^(%PY%^)

REM ---------- 2) Sanal ortam (venv) ----------
if not exist "venv\Scripts\python.exe" (
  echo [..] Sanal ortam olusturuluyor...
  %PY% -m venv venv
  if errorlevel 1 (
    color 0C
    echo [X] venv olusturulamadi. Python duzgun kurulmamis olabilir.
    echo     Python'u kaldirip https://www.python.org/downloads/ adresinden
    echo     tekrar kur ^(PATH kutusunu isaretle^) ve tekrar dene.
    pause & exit /b 1
  )
)
echo [OK] Sanal ortam hazir

REM ---------- 3) Paketleri yukle ----------
echo [..] pip guncelleniyor...
venv\Scripts\python.exe -m pip install --upgrade pip >nul 2>&1
echo [..] Gerekli paketler yukleniyor ^(2-5 dakika surebilir, bekle^)...
venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
  echo [!] Ilk denemede bazi paketler takildi, tekrar deniyorum...
  venv\Scripts\python.exe -m pip install -r requirements.txt
  if errorlevel 1 (
    color 0E
    echo.
    echo [!] Bazi paketler yuklenemedi ama cogu kuruldu.
    echo     Internet baglantini kontrol edip install.bat'i tekrar calistirabilirsin.
    echo     Devam ediyorum...
    echo.
  )
)
echo [OK] Paketler yuklendi

REM ---------- 4) Ollama (opsiyonel ama onerilir) ----------
where ollama >nul 2>&1
if errorlevel 1 (
  color 0E
  echo.
  echo [i] Ollama kurulu degil.
  echo     Ollama = UCRETSIZ yerel yapay zeka ^(internet/kredi gerekmez^).
  echo     Kurmak icin: https://ollama.com  ^(sonra "ollama pull aya-expanse:8b"^)
  echo     Simdilik kurmadan da devam edebilirsin.
  echo.
  color 0B
)

REM ---------- 5) Ayar sihirbazi ----------
echo.
echo [..] Ayar sihirbazi aciliyor ^(dil + AI + Telegram^)...
echo.
venv\Scripts\python.exe setup.py

echo.
color 0A
echo ============================================================
echo    KURULUM BITTI!  /  DONE!
echo.
echo    Botu baslatmak icin:  start.bat  ^(cift tikla^)
echo ============================================================
echo.
pause
