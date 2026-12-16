
import csv
import os

from src.honeywords.generator import generate_decoys


def run_candidate_experiment(trials=1000):
    candidate_counts = [3, 5, 7, 10, 15]

    results = []

    password = "ResearchPassword123!"

    for count in candidate_counts:
        detected = 0
        attacker_success = 0

        for _ in range(trials):
            candidates, genuine_index = generate_decoys(
                password,
                count=count
            )

            # Simulate an attacker randomly selecting one candidate.
            import secrets
            guessed_index = secrets.randbelow(len(candidates))

            if guessed_index != genuine_index:
                detected += 1
            else:
                attacker_success += 1

        detection_probability = detected / trials
        attacker_success_rate = attacker_success / trials

        theoretical_probability = (count - 1) / count

        results.append({
            "total_candidates": count,
            "trials": trials,
            "detected_attacks": detected,
            "attacker_successes": attacker_success,
            "detection_probability": detection_probability,
            "attacker_success_rate": attacker_success_rate,
            "theoretical_detection_probability": theoretical_probability
        })

        print(f"\nTotal candidates: {count}")
        print(f"Detection probability: {detection_probability:.4f}")
        print(f"Attacker success rate: {attacker_success_rate:.4f}")
        print(f"Theoretical probability: {theoretical_probability:.4f}")

    os.makedirs("results", exist_ok=True)

    output_file = "results/detection_vs_candidates.csv"

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {output_file}")


if __name__ == "__main__":
    run_candidate_experiment(trials=1000)
