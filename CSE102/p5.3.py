# Date: 02/03/2026
# 5.3 Word Reverser

text = input("Enter a sentence: ")
r_text = " ".join([w[::-1] for w in text.split()])
print(f"Result: {r_text}")