# Date: 09/03/2026
# 6.3 Line Numbering

try:
    with open(input("Enter source: ")) as f:
        data = f.read()
    with open(input("Enter destination: "), "w") as f:
        for i,line in enumerate(data.split("\n")):
            f.write(f"{i+1}. {line}\n")
    print("File created with line numbers.")
except FileNotFoundError:
    print("Source file not found!")