# esar_core.py
# Lightweight ESAR causal feasibility supervisor
# MicroPython-compatible: no NumPy, pandas, or external packages


def interval_overlap(a, b):
    """Return True if intervals [a0,a1] and [b0,b1] overlap."""
    return not (a[1] < b[0] or b[1] < a[0])


def interval_distance(a, b):
    """Distance between two intervals; 0 if they overlap."""
    if interval_overlap(a, b):
        return 0.0

    if a[1] < b[0]:
        return b[0] - a[1]

    return a[0] - b[1]


def effect_interval(nominal, operating_level, uncertainty):
    """
    Compute subsystem effect interval.

    nominal:
        nominal effect at 100% operation

    operating_level:
        fraction in [0,1]

    uncertainty:
        relative uncertainty
    """

    value = nominal * operating_level

    margin = abs(value) * uncertainty

    return (
        value - margin,
        value + margin
    )


def combined_temperature_interval(air_level,
                                  circulation_level,
                                  model_uncertainty):
    """
    Combined temperature effect of surviving
    air cooling and circulation subsystems.
    """

    air = effect_interval(
        -4.0,
        air_level,
        model_uncertainty
    )

    circulation = effect_interval(
        -2.5,
        circulation_level,
        model_uncertainty
    )

    return (
        air[0] + circulation[0],
        air[1] + circulation[1]
    )


def observed_interval(observed_rate, measurement_uncertainty):
    """
    Construct measured effect interval.
    """

    return (
        observed_rate - measurement_uncertainty,
        observed_rate + measurement_uncertainty
    )


def evaluate_sample(air_level,
                    circulation_level,
                    observed_rate,
                    measurement_uncertainty=0.10,
                    model_uncertainty=0.10):

    feasible = combined_temperature_interval(
        air_level,
        circulation_level,
        model_uncertainty
    )

    observed = observed_interval(
        observed_rate,
        measurement_uncertainty
    )

    compatible = interval_overlap(
        feasible,
        observed
    )

    residual = interval_distance(
        feasible,
        observed
    )

    return feasible, observed, compatible, residual


def evaluate_trajectory(samples,
                        budget=1.0,
                        measurement_uncertainty=0.10,
                        model_uncertainty=0.10):

    cumulative_residual = 0.0
    results = []

    for sample in samples:

        air = sample[0]
        circulation = sample[1]
        observed = sample[2]

        feasible, measured, compatible, residual = evaluate_sample(
            air,
            circulation,
            observed,
            measurement_uncertainty,
            model_uncertainty
        )

        cumulative_residual += residual

        results.append((
            feasible,
            measured,
            compatible,
            residual,
            cumulative_residual
        ))

    if cumulative_residual > budget:
        decision = "NON_REPAIR_EXPLANATION_REJECTED"
    else:
        decision = "NON_REPAIR_EXPLANATION_REMAINS_POSSIBLE"

    return results, cumulative_residual, decision