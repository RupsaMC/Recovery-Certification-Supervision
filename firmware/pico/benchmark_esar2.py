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

N = 2000
times = []

def run_esar():
    return evaluate_trajectory(
        samples,
        budget=1.0,
        measurement_uncertainty=0.10,
        model_uncertainty=0.10
    )

# Warm-up
for _ in range(50):
    run_esar()

gc.collect()

# Benchmark
for _ in range(N):
    start = time.ticks_us()
    results, J, decision = run_esar()
    elapsed = time.ticks_diff(time.ticks_us(), start)
    times.append(elapsed)

total = sum(times)
mean = total / N
minimum = min(times)
maximum = max(times)

sorted_times = sorted(times)
median = sorted_times[N // 2]
p95 = sorted_times[int(N * 0.95)]
p99 = sorted_times[int(N * 0.99)]

variance_sum = sum((t - mean) ** 2 for t in times)
std = (variance_sum / N) ** 0.5

print("ESAR benchmark: matched baseline input")
print("Iterations:", N)
print("Decision:", decision)
print("Final score:", J)
print("Mean:", mean, "us")
print("Median:", median, "us")
print("P95:", p95, "us")
print("P99:", p99, "us")
print("Minimum:", minimum, "us")
print("Maximum:", maximum, "us")
print("Std dev:", std, "us")
print("Mean latency:", mean / 1000, "ms")