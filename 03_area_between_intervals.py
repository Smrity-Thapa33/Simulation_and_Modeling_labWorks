import random
import matplotlib.pyplot as plt
def f(x):
    return x ** 2
a = 0
b = 2

# Number of random points
N = 10000

# Maximum height (for x^2 in [0,2], max is 4)
max_y = f(b)
inside = 0
x_inside = []
y_inside = []
x_outside = []
y_outside = []
for i in range(N):
    x = random.uniform(a, b)
    y = random.uniform(0, max_y)
    if y <= f(x):
        inside += 1
        x_inside.append(x)
        y_inside.append(y)
    else:
        x_outside.append(x)
        y_outside.append(y)
rectangle_area = (b - a) * max_y
estimated_area = (inside / N) * rectangle_area

print("Estimated Area =", estimated_area)
plt.figure()
plt.scatter(x_inside, y_inside, s=1)
plt.scatter(x_outside, y_outside, s=1)
x_curve = [a + (b - a) * i / 1000 for i in range(1001)]
y_curve = [f(x) for x in x_curve]
plt.plot(x_curve, y_curve)
plt.title("Monte Carlo Simulation")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

