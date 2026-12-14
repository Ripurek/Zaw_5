#pragma once
#include <vector>

using namespace std;

class PiCalculator {
private:
    long long intervals;
    int numThreads;

public:
    PiCalculator(long long intervals, int numThreads);
    double calculate(double& elapsedSeconds);
};