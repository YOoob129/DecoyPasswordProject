
import csv
import random
from pathlib import Path

from src.honeywords.generator import generate_decoys


def run_detection_experiment(
    trials=1000,
    honeyword_count=5
):
    """
    Estimate honeyword detection probability.

    Each trial represents an attacker selecting one candidate
    uniformly at random from the honeyword set.
    """

    detected = 0
    genuine_selections = 0

    for _ in range(trials):
        candidates, genuine_index = generate_decoys(
            "ResearchPassword123!",
            count=honeyword_count
        )

        selected_index = random.randrange(len(candidates))

        if selected_index == genuine_index:
            genuine_selections += 1
        else:
            detected += 1

    detection_probability = detected / trials
    attacker_success_rate = genuine_selections / trials

    return {
        "trials": trials,
        "honeyword_count": honeyword_count,
        "detection_probability": detection_probability,
        "attacker_success_rate": attacker_success_rate
    }


def save_results(results):
    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "detection_probability.csv"

    with output_file.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results.keys()
        )
        writer.writeheader()
        writer.writerow(results)

    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    results = run_detection_experiment(
        trials=1000,
        honeyword_count=5
    )

    print("\nHoneyword Detection Experiment")
    print("--------------------------------")

    for key, value in results.items():
        print(f"{key}: {value}")

    save_results(results)
