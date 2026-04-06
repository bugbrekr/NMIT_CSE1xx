import matplotlib.pyplot as plt

categories = ["Rent", "Groceries", "Utilities", "Entertainment", "Savings"]
budget = [15000, 8000, 4000, 3000, 10000]
explode = (0.1, 0, 0, 0, 0)

plt.pie(budget, labels=categories, explode=explode, autopct="%1.1f%%", shadow=True)
plt.title("Monthly Budget Allocation")
plt.show()