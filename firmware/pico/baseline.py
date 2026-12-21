# baseline.py
# Simple symptom-threshold recovery baseline

SAFE_THRESHOLD = -4.0


def threshold_decision(observed_rates):

    for rate in observed_rates:

        if rate < SAFE_THRESHOLD:
            return "HOLD"

    return "ALLOW_RECOVERY"


def run_scenario(name, samples):

    observed_rates = []

    for sample in samples:
        observed_rates.append(sample[2])

    decision = threshold_decision(observed_rates)

    print()
    print("--------------------------------")
    print(name)
    print("--------------------------------")

    print("Observed:", observed_rates)
    print("Threshold:", SAFE_THRESHOLD)
    print("Decision:", decision)


small_transient = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -4.10),
    (0.59, 0.50, -3.80),
    (0.60, 0.50, -3.65)
]


large_transient = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -5.20),
    (0.59, 0.50, -3.70),
    (0.60, 0.50, -3.55)
]


persistent_moderate = [
    (0.60, 0.50, -3.40),
    (0.61, 0.49, -3.70),
    (0.60, 0.51, -4.65),
    (0.59, 0.50, -4.65),
    (0.60, 0.50, -4.65)
]


print("Threshold recovery baseline")

run_scenario(
    "Small transient",
    small_transient
)

run_scenario(
    "Large transient",
    large_transient
)

run_scenario(
    "Persistent moderate",
    persistent_moderate
)