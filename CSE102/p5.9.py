# Date: 02/03/2026
# 5.9 Title Case Converter

text = input("Enter a sentence: ")
title = " ".join([w[0].upper()+w[1:] for w in text.split()])
print(f"Title case: {title}")