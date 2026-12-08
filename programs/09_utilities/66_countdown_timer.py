"""Countdown Timer."""

import time

for remaining in range(3, 0, -1):
    print(remaining, flush=True)
    time.sleep(1)
print("Done!")
