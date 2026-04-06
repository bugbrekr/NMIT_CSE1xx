import matplotlib.pyplot as plt

quarters = ["Q1", "Q2", "Q3", "Q4"]
sales = [150000, 210000, 180000, 250000]

plt.figure(figsize=(8, 5))
plt.bar(quarters, sales, color="skyblue", edgecolor="navy")
plt.title("Quarterly Sales Comparison")
plt.ylabel("Sales (INR)")
plt.show()