import time
import gc

from esar_core import evaluate_trajectory


# -------------------------------------------------
# Base ESAR trajectory
# -------------------------------------------------

base_samples = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -5.20),
    (0.59, 0.50, -3.70),
    (0.60, 0.50, -3.55)
]


# -------------------------------------------------
# Build longer trajectories
# -------------------------------------------------

def make_trajectory(length):

    trajectory = []

    for i in range(length):
        trajectory.append(
            base_samples[i % len(base_samples)]
        )

    return trajectory


# -------------------------------------------------
# Benchmark
# -------------------------------------------------

lengths = [5, 10, 20, 50, 100]

N = 500


print("ESAR scalability benchmark")
print("Iterations per trajectory:", N)
print()


for length in lengths:

    samples = make_trajectory(length)

    # Warm-up
    for _ in range(10):

        evaluate_trajectory(
            samples,
            budget=1.0,
            measurement_uncertainty=0.10,
            model_uncertainty=0.10
        )

    gc.collect()

    times = []

    for _ in range(N):

        start = time.ticks_us()

        results, J, decision = evaluate_trajectory(
            samples,
            budget=1.0,
            measurement_uncertainty=0.10,
            model_uncertainty=0.10
        )

        elapsed = time.ticks_diff(
            time.ticks_us(),
            start
        )

        times.append(elapsed)

    # Statistics
    total = 0

    for t in times:
        total += t

    mean = total / N

    minimum = min(times)
    maximum = max(times)

    sorted_times = sorted(times)
    median = sorted_times[N // 2]

    variance_sum = 0

    for t in times:
        variance_sum += (t - mean) ** 2

    std = (variance_sum / N) ** 0.5

    print(
        "Samples: %3d | "
        "Mean: %8.3f ms | "
        "Median: %8.3f ms | "
        "Min: %6.3f ms | "
        "Max: %6.3f ms | "
        "Std: %6.3f ms | "
        "J_L: %.4f"
        % (
            length,
            mean / 1000,
            median / 1000,
            minimum / 1000,
            maximum / 1000,
            std / 1000,
            J
        )
    )