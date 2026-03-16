# Date: 16/03/2026
# 7.3 Employee Class

class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary
    def calculate_hra(self):
        return self.basic_salary * 0.4
    def calculate_da(self):
        return self.basic_salary * 0.6
    def calculate_gross(self):
        return self.basic_salary + self.calculate_hra() + self.calculate_da()
    def display(self):
        print("\n=== Employee Details ===")
        print(f"Name: {self.name}")
        print(f"Basic Salary: {self.basic_salary:.2f}")
        print(f"HRA (40%): {self.calculate_hra():.2f}")
        print(f"DA (60%): {self.calculate_da():.2f}")
        print(f"Gross Salary: {self.calculate_gross():.2f}")

name = input("Enter name: ")
basic_salary = float(input("Enter basic salary: "))
emp = Employee(name, basic_salary)
emp.display()

