import matplotlib.pyplot as plt

dates = ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05"]
values = [100, 120, 115, 130, 140]

plt.figure(figsize=(10, 5))
plt.plot(dates, values, marker="o")
plt.title("Daily Progress Tracker")
plt.xticks(rotation=45)
plt.xlabel("Date")
plt.ylabel("Score")
plt.tight_layout()
plt.show()