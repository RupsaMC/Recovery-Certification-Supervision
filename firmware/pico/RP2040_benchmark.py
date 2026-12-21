
import time
import math
import gc
import machine

decay = math.exp(-2.0 / 4.0)
residual_gain = 4.0 * (1.0 - decay)
B_ESAR_FIXED = 0.0
gap = 0.08
N = 20000

def esar_update(gap, J, previous_J):
    J = decay * J + residual_gain * gap
    persistence = min(previous_J, J) > B_ESAR_FIXED
    return J, persistence

J = 0.0
previous_J = 0.0

for _ in range(2000):
    J, persistence = esar_update(gap, J, previous_J)
    previous_J = J

gc.collect()
times = []

for run in range(5):
    J = 0.0
    previous_J = 0.0

    irq_state = machine.disable_irq()
    start = time.ticks_us()

    for _ in range(N):
        J, persistence = esar_update(gap, J, previous_J)
        previous_J = J

    elapsed = time.ticks_diff(time.ticks_us(), start)
    machine.enable_irq(irq_state)

    times.append(elapsed / N)

times.sort()

print("Isolated RP2040 ESAR update benchmark")
print("Per-update times (us):", times)
print("Median time per update (us):", times[2])
print("Minimum time per update (us):", times[0])
print("Maximum time per update (us):", times[-1])
print("Final evidence:", J)
print("Free RAM:", gc.mem_free())
