import time

time.time()                  # Current timestamp
time.sleep(2)                # Pause 2 seconds

t = time.localtime()         # Current local time
time.strftime("%d-%m-%Y", t) # Format time