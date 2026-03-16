# Date: 02/03/2026
# 5.1 Vowel Counter

text = input("Enter a string: ")
count = sum([1 for c in text if c.lower() in "aeiou"])
print(f"Number of vowels: {count}")