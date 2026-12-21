
import time
import math
import gc
import machine

EVIDENCE_DT = 2.0
LEAK_TAU_MIN = 4.0
B_ESAR_FIXED = 0.0

decay = math.exp(-EVIDENCE_DT / LEAK_TAU_MIN)
residual_gain = LEAK_TAU_MIN * (1.0 - decay)

N_UPDATES = 100000
WARMUP = 2000

def esar_update(gap, J, previous_J):
    J = decay * J + residual_gain * gap
    persistence = min(previous_J, J) > B_ESAR_FIXED
    return J, persistence

J = 0.0
previous_J = 0.0

# Warm-up without allocating an input array
for i in range(WARMUP):
    gap = 0.05 + (i % 20) * 0.002
    J, persistence = esar_update(gap, J, previous_J)
    previous_J = J

gc.collect()

irq_state = machine.disable_irq()
start = time.ticks_us()

for i in range(N_UPDATES):
    gap = 0.05 + (i % 20) * 0.002
    J, persistence = esar_update(gap, J, previous_J)
    previous_J = J

elapsed_us = time.ticks_diff(time.ticks_us(), start)
machine.enable_irq(irq_state)

print("RP2040 ESAR incremental benchmark")
print("--------------------------------")
print("Updates:", N_UPDATES)
print("Total time (us):", elapsed_us)
print("Mean time per update (us):", elapsed_us / N_UPDATES)
print("Final evidence:", J)
print("Persistence condition:", persistence)
print("Free RAM:", gc.mem_free())
print("Decay:", decay)
print("Residual gain:", residual_gain)
