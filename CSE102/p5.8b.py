# Date: 02/03/2026
# 5.8 String Decompressor (e.g. "a3b2c" -> "aaabbc")

import re

text = input("Enter a string: ")
decompressed = ""
for i in re.findall(r"(\w\d?)", text):
    if len(i) == 1:
        decompressed += i
        continue
    decompressed += i[0]*int(i[1])

print(f"Decompressed: {decompressed}")
