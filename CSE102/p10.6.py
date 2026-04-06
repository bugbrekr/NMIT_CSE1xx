import matplotlib.pyplot as plt
import numpy as np

students = ["Alice", "Bob", "Charlie"]
math = [85, 70, 95]
science = [90, 75, 78]

x = np.arange(len(students))
width = 0.35

plt.bar(x - width/2, math, width, label="Math", color="blue")
plt.bar(x + width/2, science, width, label="Science", color="green")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Subject-wise Performance")
plt.xticks(x, students)
plt.legend()
plt.show()