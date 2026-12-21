# main.py
import time
from esar_core import evaluate_trajectory


# -------------------------------------------------
# ESAR experimental scenarios
# -------------------------------------------------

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


def run_experiment(name, samples):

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

    print()
    print("--------------------------------")
    print(name)
    print("--------------------------------")

    for i, result in enumerate(results):

        feasible = result[0]
        observed = result[1]
        compatible = result[2]
        residual = result[3]
        cumulative = result[4]

        print(
            "t%d | feasible=%s | observed=%s | "
            "compatible=%s | residual=%.4f | J=%.4f"
            % (
                i,
                str(feasible),
                str(observed),
                str(compatible),
                residual,
                cumulative
            )
        )

    print()
    print("J_L =", J)
    print("Decision =", decision)
    print("Execution time =", elapsed, "microseconds")


print("ESAR MicroPython Embedded Supervisor")
print("Raspberry Pi Pico")
print()

run_experiment(
    "Small transient",
    small_transient
)

run_experiment(
    "Large transient",
    large_transient
)

run_experiment(
    "Persistent moderate",
    persistent_moderate
)