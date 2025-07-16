import numpy as np
import matplotlib.pyplot as plt

# Line 1 coordinates
x1 = np.array([1, 2, 3])
y1 = np.array([2, 4, 1])

# Line 2 coordinates
x2 = np.array([1, 2, 3])
y2 = np.array([4, 1, 3])

# Plotting both lines
plt.plot(x1, y1, label='Line 1', color='blue', marker='o')
plt.plot(x2, y2, label='Line 2', color='green', marker='x')

# Graph settings
plt.title('Graph of Two Intersecting Lines')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.legend()

plt.grid(True)

# Show the plot
plt.show()
