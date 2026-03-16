# Date: 02/03/2026
# 5.7 Anagram Checker

s1 = input("Enter first string: ").replace(" ", "").lower()
s2 = input("Enter second string: ").replace(" ", "").lower()
is_anagram = sorted(s1) == sorted(s2)
print(f"Strings are{' ' if is_anagram else ' not '}anagrams")
