# Date: 16/03/2026
# 7.6 Time Class

from typing import Self

class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    @classmethod
    def _from_seconds(cls, seconds):
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60
        return cls(hours, minutes, seconds)
    def _to_seconds(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds
    def add_time(self, other: Self):
        total_seconds = self._to_seconds() + other._to_seconds()
        return self._from_seconds(total_seconds)
    def __repr__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

print("Enter first time: ")
h1 = int(input("Hours: "))
m1 = int(input("Minutes: "))
s1 = int(input("Seconds: "))
t1 = Time(h1, m1, s1)

print("\nEnter second time: ")
h2 = int(input("Hours: "))
m2 = int(input("Minutes: "))
s2 = int(input("Seconds: "))
t2 = Time(h2, m2, s2)

print("\nTime 1: ", t1)
print("\nTime 2: ", t2)
print("\nSum: ", t1.add_time(t2))
