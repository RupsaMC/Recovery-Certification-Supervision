import time
import gc

SAFE_THRESHOLD = -4.0

samples = [
    (0.60, 0.50, -5.20),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -3.40),
    (0.59, 0.50, -3.70),
    (0.60, 0.50, -3.55)
]


def threshold_decision(samples):

    for sample in samples:

        observed_rate = sample[2]

        if observed_rate < SAFE_THRESHOLD:
            return "HOLD"

    return "ALLOW_RECOVERY"


N = 1000

times = []

# Warm-up
for _ in range(20):
    threshold_decision(samples)

gc.collect()

# Benchmark
for _ in range(N):

    start = time.ticks_us()

    decision = threshold_decision(samples)

    elapsed = time.ticks_diff(
        time.ticks_us(),
        start
    )

    times.append(elapsed)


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


print("Threshold baseline benchmark")
print("Iterations:", N)
print("Decision:", decision)
print()

print("Minimum:", minimum, "us")
print("Maximum:", maximum, "us")
print("Mean:", mean, "us")
print("Median:", median, "us")
print("Std dev:", std, "us")
print()

print("Mean latency:", mean / 1000, "ms")