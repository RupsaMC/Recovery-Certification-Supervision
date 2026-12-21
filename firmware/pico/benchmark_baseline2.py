import time
import gc

SAFE_THRESHOLD = -4.0

# Exact same input as ESAR large-transient scenario
samples = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -5.20),
    (0.59, 0.50, -3.70),
    (0.60, 0.50, -3.55)
]

def threshold_decision(samples):
    for sample in samples:
        observed_rate = sample[2]

        if observed_rate < SAFE_THRESHOLD:
            return "HOLD"

    return "ALLOW_RECOVERY"


N = 2000
times = []

# Warm-up
for _ in range(50):
    threshold_decision(samples)

gc.collect()

# Benchmark
for _ in range(N):
    start = time.ticks_us()
    decision = threshold_decision(samples)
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

print("Threshold baseline: matched ESAR input")
print("Iterations:", N)
print("Decision:", decision)
print("Mean:", mean, "us")
print("Median:", median, "us")
print("P95:", p95, "us")
print("P99:", p99, "us")
print("Minimum:", minimum, "us")
print("Maximum:", maximum, "us")
print("Std dev:", std, "us")
print("Mean latency:", mean / 1000, "ms")