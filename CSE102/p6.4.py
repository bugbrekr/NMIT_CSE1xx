# Date: 09/03/2026
# 6.4 Search in File

try:
    with open(input("Enter filename: ")) as f:
        lines = f.readlines()
    search_term = input("Enter search phrase: ")
    found = False
    for i,line in enumerate(lines):
        if search_term in line:
            print(f"Line {i+1}: {line.strip()}")
            found = True
    if not found:
        print(f"'{search_term}' not found.")
except FileNotFoundError:
    print("File not found!")