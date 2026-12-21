import time
import gc
from esar_core import evaluate_trajectory

trajectory = [
    (35.0, 0.65, 0.60),
    (34.8, 0.67, 0.61),
    (34.6, 0.69, 0.62),
    (34.4, 0.70, 0.63),
    (34.2, 0.68, 0.64),
]

B = 1.0
N_RUNS = 2000

times_us = []

gc.collect()

for i in range(N_RUNS):
    if i % 100 == 0:
        gc.collect()

    start = time.ticks_us()
    evaluate_trajectory(trajectory, B)
    elapsed = time.ticks_diff(time.ticks_us(), start)
    times_us.append(elapsed)

times_sorted = sorted(times_us)

def percentile(values, p):
    index = int((len(values) - 1) * p)
    return values[index]

total = 0
for t in times_us:
    total += t

mean_us = total / len(times_us)
median_us = percentile(times_sorted, 0.50)
p95_us = percentile(times_sorted, 0.95)
p99_us = percentile(times_sorted, 0.99)

variance_sum = 0
for t in times_us:
    variance_sum += (t - mean_us) ** 2

std_us = (variance_sum / (len(times_us) - 1)) ** 0.5

print("Repeated ESAR timing (microseconds)")
print("Runs:", len(times_us))
print("Mean:", mean_us)
print("Median:", median_us)
print("P95:", p95_us)
print("P99:", p99_us)
print("Maximum:", max(times_us))
print("Standard deviation:", std_us)
print("Runs above 5 ms:", sum(t > 5000 for t in times_us))
print("Runs above 10 ms:", sum(t > 10000 for t in times_us))
print("Runs above 20 ms:", sum(t > 20000 for t in times_us))