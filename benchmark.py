import subprocess
import re
import csv
import os
import matplotlib.pyplot as plt

EXECUTABLE = os.path.join("build", "pi_calc.exe")
INTERVALS_LIST = [100_000_000, 1_000_000_000, 3_000_000_000]
THREADS_RANGE = range(1, 51)
CSV_FILENAME = "wyniki_testow.csv"
PLOT_FILENAME = "wykres_czas_watki.png"


def run_single_test(intervals: int, threads: int):
    result = subprocess.run(
        [EXECUTABLE, str(intervals), str(threads)],
        capture_output=True,
        text=True,
        check=True
    )
    output = result.stdout

    pi_match = re.search(r"Wynik PI:\s*([0-9.]+)", output)
    time_match = re.search(r"Czas obliczen:\s*([0-9.]+)", output)

    if not pi_match or not time_match:
        raise RuntimeError(f"Nie udalo sie sparsowac wyjscia programu:\n{output}")

    return float(pi_match.group(1)), float(time_match.group(1))


def main():
    if not os.path.exists(EXECUTABLE):
        print(f"Brak pliku {EXECUTABLE}. Najpierw uruchom build.bat!")
        return

    results = {intervals: [] for intervals in INTERVALS_LIST}

    with open(CSV_FILENAME, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file, delimiter=";")
        writer.writerow(["Podzialy", "Watki", "Wynik_PI", "Czas_s"])

        for intervals in INTERVALS_LIST:
            print(f"\n=== Rozpoczynam testy dla {intervals:,} podzialow ===".replace(",", " "))
            for threads in THREADS_RANGE:
                pi_val, elapsed = run_single_test(intervals, threads)
                results[intervals].append((threads, elapsed))
                writer.writerow([intervals, threads, f"{pi_val:.15f}", f"{elapsed:.6f}"])
                print(f"Podzialy: {intervals:>12} | Watki: {threads:>2} | Czas: {elapsed:>8.6f} s | PI: {pi_val:.12f}")

    print(f"\nZapisano surowe wyniki do pliku: {CSV_FILENAME}")

    plt.figure(figsize=(11, 6))
    labels = {
        100_000_000: "100 000 000 podziałów",
        1_000_000_000: "1 000 000 000 podziałów",
        3_000_000_000: "3 000 000 000 podziałów",
    }

    for intervals in INTERVALS_LIST:
        x_threads = [item[0] for item in results[intervals]]
        y_times = [item[1] for item in results[intervals]]
        plt.plot(x_threads, y_times, marker="o", markersize=3, linewidth=1.8, label=labels[intervals])

    plt.title("Czas obliczania liczby π w zależności od liczby wątków", fontsize=13, fontweight="bold")
    plt.xlabel("Liczba wątków", fontsize=11)
    plt.ylabel("Czas obliczeń [s]", fontsize=11)
    plt.xticks(range(0, 51, 5))
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(fontsize=10)
    plt.tight_layout()
    plt.savefig(PLOT_FILENAME, dpi=300)
    print(f"Wygenerowano wykres: {PLOT_FILENAME}")
    plt.show()


if __name__ == "__main__":
    main()