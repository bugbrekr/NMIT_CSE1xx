# Date: 02/03/2026
# 5.8 String Compressor (e.g. "aaabbc" -> "a3b2c")

import re

text = input("Enter a string: ")
compressed = ""
i = 0
while i < len(text):
    c = text[i]
    a, b = re.match(f"({c}+)", text[i:]).span()
    count = b-a
    compressed += c+(str(count) if count > 1 else "")
    i += b

print(f"Compressed: {compressed}")
