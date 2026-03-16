# Date: 02/03/2026
# 5.5 Character Frequency

text = input("Enter a string: ")
frequency = {}
for c in text:
    frequency[c] = frequency.get(c, 0) + 1

for c, f in sorted(frequency.items(), key=lambda a: a[1], reverse=True):
    print(f"'{c}': {f}")