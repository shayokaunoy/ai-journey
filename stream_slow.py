import time

parts = ["The visor", "was down", "the race", "started"]

for part in parts:
    print(part, end="", flush=True)
    time.sleep(1)

print()