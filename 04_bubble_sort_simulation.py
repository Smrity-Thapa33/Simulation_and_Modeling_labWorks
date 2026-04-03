import random
import matplotlib.pyplot as plt
import time
arr = random.sample(range(10, 100), 12)
n = len(arr)
plt.ion()
fig, ax = plt.subplots()
colors = [plt.cm.tab20(i) for i in range(n)]
bars = ax.bar(range(n), arr, color=colors)
ax.set_title("Bubble Sort – Colored Rod Comparison")
ax.set_xlabel("Index")
ax.set_ylabel("Rod Length")
plt.pause(1)
for i in range(n - 1):
    for j in range(n - i - 1):

        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            colors[j], colors[j + 1] = colors[j + 1], colors[j]
        for bar, height, color in zip(bars, arr, colors):
            bar.set_height(height)
            bar.set_color(color)
        plt.pause(0.5)
plt.ioff()
plt.show()
print("Sorted Array:", arr)

