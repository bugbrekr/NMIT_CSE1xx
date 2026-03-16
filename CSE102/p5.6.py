# Date: 02/03/2026
# 5.6 First Non-Repeating Character

text = input("Enter a string: ")

for c in text:
    if text.count(c) == 1:
        print(f"First non-repeating character: {c}")
        break
else:
    print("No non-repeating characters found.")