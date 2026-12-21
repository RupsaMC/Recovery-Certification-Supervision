import time

print("ESAR Raspberry Pi Pico test")

start = time.ticks_us()

x = 0
for i in range(1000):
    x += i

elapsed = time.ticks_diff(time.ticks_us(), start)

print("Computation result:", x)
print("Execution time:", elapsed, "microseconds")