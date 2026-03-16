# Date: 09/02/2026
# 3.10 area functions

import math

def area_circle(r):
    return math.pi*r**2

def area_rectangle(l, w):
    return l*w

def area_triangle(b, h):
    return 0.5*b*h

shape = input("Choose shape ([c]ircle/[r]ectangle/[t]riangle): ")
if shape == "c":
    r = float(input("Enter radius: "))
    print(f"Area = {area_circle(r):.2f}sq.units")
elif shape == "r":
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print(f"Area = {area_rectangle(l, w):.2f}sq.units")
elif shape == "t":
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print(f"Area = {area_triangle(b, h):.2f}sq.units")
