
import csv
import math
import statistics
import time
import uuid
from pathlib import Path

from src.auth.database import initialize_database
from src.auth.authentication import register_user, login_user
from src.auth.honeyword_authentication import (
    initialize_system,
    register_honeyword_user,
    login_honeyword_user
)


PASSWORD = "ResearchPassword123!"
TRIALS = 30
WARMUP_TRIALS = 3


def percentile_95(values):
    """Calculate the 95th percentile using the nearest-rank method."""
    ordered = sorted(values)
    index = math.ceil(0.95 * len(ordered)) - 1
    return ordered[index]


def run_latency_experiment():
    initialize_database()
    initialize_system()

    # Unique usernames avoid conflicts with existing accounts.
    run_id = uuid.uuid4().hex[:10]

    conventional_username = f"latency_classic_{run_id}"
    honeyword_username = f"latency_honey_{run_id}"

    # Registration happens before timing measurements.
    if not register_user(conventional_username, PASSWORD):
        raise RuntimeError("Conventional test account registration failed.")

    if not register_honeyword_user(honeyword_username, PASSWORD):
        raise RuntimeError("Honeyword test account registration failed.")

    methods = [
        (
            "Conventional",
            lambda: login_user(conventional_username, PASSWORD),
            True
        ),
        (
            "Honeyword",
            lambda: login_honeyword_user(honeyword_username, PASSWORD),
            "AUTHENTICATED"
        )
    ]

    # Warm-up trials are excluded from recorded measurements.
    for _, login_function, expected_result in methods:
        for _ in range(WARMUP_TRIALS):
            if login_function() != expected_result:
                raise RuntimeError("Authentication warm-up failed.")

    measurements = {
        "Conventional": [],
        "Honeyword": []
    }

    # Alternate methods to reduce systematic timing bias.
    for trial in range(1, TRIALS + 1):
        for method_name, login_function, expected_result in methods:

            start = time.perf_counter()
            result = login_function()
            elapsed_ms = (time.perf_counter() - start) * 1000

            if result != expected_result:
                raise RuntimeError(
                    f"{method_name} authentication failed: {result}"
                )

            measurements[method_name].append(elapsed_ms)

    return measurements


def save_results(measurements):
    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    raw_file = output_dir / "latency_measurements.csv"
    summary_file = output_dir / "latency_summary.csv"

    # Save every individual measurement.
    with raw_file.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["method", "trial", "latency_ms"])

        for method, values in measurements.items():
            for trial, latency in enumerate(values, start=1):
                writer.writerow([method, trial, f"{latency:.4f}"])

    # Calculate summary statistics.
    summary_rows = []

    for method, values in measurements.items():
        summary = {
            "method": method,
            "trials": len(values),
            "mean_ms": statistics.mean(values),
            "median_ms": statistics.median(values),
            "p95_ms": percentile_95(values),
            "min_ms": min(values),
            "max_ms": max(values)
        }

        summary_rows.append(summary)

    with summary_file.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=summary_rows[0].keys()
        )
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"\nIndividual results: {raw_file}")
    print(f"Summary results: {summary_file}")

    print("\nAUTHENTICATION LATENCY RESULTS")
    print("-" * 65)

    for row in summary_rows:
        print(f"\nMethod: {row['method']}")
        print(f"Trials: {row['trials']}")
        print(f"Average: {row['mean_ms']:.2f} ms")
        print(f"Median: {row['median_ms']:.2f} ms")
        print(f"95th percentile: {row['p95_ms']:.2f} ms")
        print(f"Minimum: {row['min_ms']:.2f} ms")
        print(f"Maximum: {row['max_ms']:.2f} ms")


if __name__ == "__main__":
    results = run_latency_experiment()
    save_results(results)
