@echo off
if not exist build mkdir build

where g++ >nul 2>nul
if %errorlevel%==0 (
    echo Kompilacja przy uzyciu g++ (MinGW/POSIX)...
    g++ -O3 -std=c++17 -Wall -Wextra -pedantic -pthread main.cpp PiCalculator.cpp -o build/pi_calc.exe
    if %errorlevel%==0 (
        echo Sukces: build\pi_calc.exe
    ) else (
        echo Blad kompilacji g++!
    )
    exit /b %errorlevel%
)

where cl >nul 2>nul
if %errorlevel%==0 (
    echo Kompilacja przy uzyciu MSVC cl.exe...
    cl /O2 /std:c++17 /EHsc /W4 main.cpp PiCalculator.cpp /Fe:build\pi_calc.exe
    if %errorlevel%==0 (
        echo Sukces: build\pi_calc.exe
    ) else (
        echo Blad kompilacji cl!
    )
    exit /b %errorlevel%
)

echo Nie znaleziono kompilatora g++ ani cl w zmiennej PATH.
exit /b 1