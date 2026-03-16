# Date: 09/02/2026
# 3.4 sum of natural numbers

def sum_natural(n):
    if n == 1:
        return 1
    else:
        return n + sum_natural(n-1)

n = int(input("Enter n: "))
print(f"Sum of first {n} natural numbers: {sum_natural(n)}")