# Date: 09/02/2026
# 3.5 string reverser (recursive)

def reverse_string(s):
    if len(s) == 1:
        return s
    return s[-1] + reverse_string(s[:-1])

s = input("Enter string to reverse: ")
print(f"Reversed string: {reverse_string(s)}")