import time

replies = [503, 503, "Hello!", "Hello again!"]

for reply in replies:
    if reply == 503:
        print("Server is busy, waiting 2 seconds...")
        time.sleep(2)
    else:
        print("Answer:", reply)
        break
print("Done")