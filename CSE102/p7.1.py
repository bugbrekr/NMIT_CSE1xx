# Date: 16/03/2026
# 7.1 Student Class

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks
    def calcualte_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "F"
    def __str__(self):
        print(f"\n=== Student Details ===")
        print(f"Name: {self.name}")
        print(f"Roll: {self.roll}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {self.calcualte_grade()}")

name = input("Enter name: ")
roll = input("Etner roll number: ")
marks = float(input("Enter marks: "))
student = Student(name, roll, marks)
student.display()
