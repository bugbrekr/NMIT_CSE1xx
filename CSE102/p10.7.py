import matplotlib.pyplot as plt

years = [2010, 2012, 2014, 2016, 2018, 2020]
pop = [1.2, 1.25, 1.3, 1.35, 1.38, 1.42]

plt.plot(years, pop, marker="s", color="purple", label="Population (Billion)")
plt.title("Population Growth Trend")
plt.xlabel("Year")
plt.ylabel("Population")
plt.legend()
plt.show()