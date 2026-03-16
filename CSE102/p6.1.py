# Date: 09/03/2026
# 6.1 Character Counter

try:
    with open(input("Enter filename: ")) as f:
        data = f.read()
    characters = len(data)
    words = len(data.split())
    lines = len(data.split("\n"))
    print(f"Characters: {characters}")
    print(f"Words: {words}")
    print(f"Lines: {lines}")
except FileNotFoundError:
    print("File not found!")
