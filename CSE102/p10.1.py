import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
temp = [22, 24, 28, 32, 35, 38]

plt.figure(figsize=(8, 5))
plt.plot(months, temp, marker="o", color="red", linestyle="-")
plt.title("Monthly Temperature Trends")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()