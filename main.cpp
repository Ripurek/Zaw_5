#include <iostream>
#include <iomanip>
#include <string>
#include "PiCalculator.h"

using namespace std;

int main(int argc, char* argv[]) {
    long long intervals = 0;
    int numThreads = 0;

    if (argc == 3) {
        intervals = stoll(argv[1]);
        numThreads = stoi(argv[2]);
    } else {
        cout << "Podaj liczbe podzialow calki: ";
        cin >> intervals;
        cout << "Podaj liczbe watkow: ";
        cin >> numThreads;
    }

    if (intervals <= 0 || numThreads <= 0) {
        cerr << "Blad: Liczba podzialow oraz liczba watkow musza byc dodatnie." << endl;
        return 1;
    }

    if (numThreads > intervals) {
        numThreads = static_cast<int>(intervals);
    }

    PiCalculator calculator(intervals, numThreads);
    double elapsedSeconds = 0.0;
    double pi = calculator.calculate(elapsedSeconds);

    cout << fixed << setprecision(15);
    cout << "Wynik PI: " << pi << endl;
    cout << setprecision(6);
    cout << "Czas obliczen: " << elapsedSeconds << " s" << endl;

    return 0;
}