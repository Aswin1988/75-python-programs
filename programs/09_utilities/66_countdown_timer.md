# 66. Countdown Timer

## Goal
Countdown Timer.

## How it works
A descending range and sleep create a short countdown.

## Code
```python
import time

for remaining in range(3, 0, -1):
    print(remaining, flush=True)
    time.sleep(1)
print("Done!")
```

## Run it
```bash
python programs/09_utilities/66_countdown_timer.py
```

## Example output
The output below excludes input prompts.

```text
3
2
1
Done!
```

## Try it yourself
Start from five.
