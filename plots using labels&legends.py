import matplotlib.pyplot as plt

x = [1,2,3]
y = [10,20,30]

plt.plot(x, y, label="Line")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.show()