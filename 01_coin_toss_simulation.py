# Coin Toss Simulation with Millisecond Intervals
import random
import time
import matplotlib.pyplot as plt

# Parameters
tosses = 400  # Number of tosses (reduced for visible delay; change to 1000 if needed)
interval_ms = 10  # Interval in milliseconds
heads = 0
tails = 0
head_counts = []
tail_counts = []

# Simulation
for i in range(tosses):
    num = random.randint(0, 1)
    if num == 0:
        heads += 1
    else:
        tails += 1
    head_counts.append(heads)
    tail_counts.append(tails)
    time.sleep(interval_ms / 1000.0)  # Convert ms to seconds
print("Final Results After", tosses, "Tosses")
print("Heads:", heads)
print("Tails:", tails)

# Plot 1: Heads Count
plt.figure()
plt.plot(head_counts)
plt.title("Heads Count Over Time")
plt.xlabel("Number of Tosses")
plt.ylabel("Heads Count")
plt.show()

# Plot 2: Tails Count
plt.figure()
plt.plot(tail_counts)
plt.title("Tails Count Over Time")
plt.xlabel("Number of Tosses")
plt.ylabel("Tails Count")
plt.show()

