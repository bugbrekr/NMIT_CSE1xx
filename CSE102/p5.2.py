# Date: 02/03/2026
# 5.2 Palindrome String

text = input("Enter a string: ").lower().replace(" ", "")
is_palindrome = text == text[::-1]
print(f"{text} is {'' if is_palindrome else 'not '}a palindrome.")
