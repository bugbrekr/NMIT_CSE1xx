import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 1. Line Plot
axes[0, 0].plot([1, 2, 3, 4], [10, 20, 25, 30], color="r")
axes[0, 0].set_title("Sales Trend")

# 2. Bar Chart
axes[0, 1].bar(["A", "B", "C"], [5, 10, 8], color="g")
axes[0, 1].set_title("Category Comparison")

# 3. Scatter Plot
axes[1, 0].scatter([1, 2, 3, 4], [4, 3, 2, 1], color="b")
axes[1, 0].set_title("Correlation")

# 4. Pie Chart
axes[1, 1].pie([40, 60], labels=["X", "Y"], autopct="%d%%")
axes[1, 1].set_title("Proportion")

plt.tight_layout()
plt.show()