import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
attendance = [55, 52, 58, 48, 45]

plt.plot(days, attendance, color="teal", marker="D", markersize=8)
plt.title("Daily Class Attendance")
plt.xlabel("Day")
plt.ylabel("Number of Students")
plt.ylim(0, 60)
plt.show()