#include "PiCalculator.h"
#include <thread>
#include <chrono>
#include <numeric>

using namespace std;

PiCalculator::PiCalculator(long long intervals, int numThreads)
    : intervals(intervals), numThreads(numThreads) {}

double PiCalculator::calculate(double& elapsedSeconds) {
    auto startTime = chrono::high_resolution_clock::now();

    double step = 1.0 / static_cast<double>(intervals);
    vector<double> partialSums(numThreads, 0.0);
    vector<thread> threads;
    threads.reserve(numThreads);

    long long chunkSize = intervals / numThreads;

    for (int t = 0; t < numThreads; ++t) {
        long long startIdx = t * chunkSize;
        long long endIdx = (t == numThreads - 1) ? intervals : startIdx + chunkSize;

        threads.emplace_back([&, t, startIdx, endIdx]() {
            double localSum = 0.0;
            for (long long i = startIdx; i < endIdx; ++i) {
                double x = (static_cast<double>(i) + 0.5) * step;
                localSum += 4.0 / (1.0 + x * x);
            }
            partialSums[t] = localSum;
        });
    }

    for (auto& th : threads) {
        if (th.joinable()) {
            th.join();
        }
    }

    double totalSum = accumulate(partialSums.begin(), partialSums.end(), 0.0);
    double pi = totalSum * step;

    auto endTime = chrono::high_resolution_clock::now();
    elapsedSeconds = chrono::duration<double>(endTime - startTime).count();

    return pi;
}