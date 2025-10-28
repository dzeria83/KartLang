@echo off
echo [⚙️] KartLang v0.4 Installer by Dimitri Dzeria
where python >nul 2>nul
if %errorlevel% neq 0 (
  echo Python ვერ მოიძებნა! დააყენე Python3 და სცადე თავიდან.
  exit /b
)
mkdir "%ProgramFiles%\KartLang" >nul
copy kartlang.py "%ProgramFiles%\KartLang\kartlang.py" >nul
echo @python "%ProgramFiles%\KartLang\kartlang.py" %%* > "%ProgramFiles%\KartLang\kart.bat"
setx PATH "%ProgramFiles%\KartLang;%PATH%"
echo [✅] KartLang დაყენდა. გამოიყენე: kart run hello.krt
pause
