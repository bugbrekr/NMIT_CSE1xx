import matplotlib.pyplot as plt

regions = ["North", "South", "East", "West"]
laptops = [500, 600, 450, 700]
mobiles = [800, 900, 750, 1000]

plt.bar(regions, laptops, label="Laptops", color="red")
plt.bar(regions, mobiles, bottom=laptops, label="Mobiles", color="gold")
plt.title("Product Sales by Region")
plt.ylabel("Units Sold")
plt.legend()
plt.show()
