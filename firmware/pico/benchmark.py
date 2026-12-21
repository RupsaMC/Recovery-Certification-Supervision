import time
import gc

from esar_core import evaluate_trajectory


samples = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -5.20),
    (0.59, 0.50, -3.70),
    (0.60, 0.50, -3.55)
]


N = 1000

times = []

print("ESAR embedded benchmark")
print("Iterations:", N)
print()


# Warm-up
for _ in range(20):
    evaluate_trajectory(
        samples,
        budget=1.0,
        measurement_uncertainty=0.10,
        model_uncertainty=0.10
    )


gc.collect()


# Measurement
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


print("Decision:", decision)
print("J_L:", J)
print()

print("Minimum:", minimum, "us")
print("Maximum:", maximum, "us")
print("Mean:", mean, "us")
print("Median:", median, "us")
print("Std dev:", std, "us")
print()

print("Mean latency:", mean / 1000, "ms")