@echo off
if not exist build mkdir build
g++ -O3 -std=c++17 -Wall -Wextra -pedantic -pthread main.cpp PiCalculator.cpp -o build\pi_calc.exe
if errorlevel 1 goto err
echo Sukces: build\pi_calc.exe
exit /b 0

:err
echo Blad kompilacji!
exit /b 1