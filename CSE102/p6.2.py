# Date: 09/03/2026
# 6.2 File Copy

try:
    with open(input("Enter source filename: ")) as f:
        data = f.read()
    with open(input("Enter destiantion filename: "), "w") as f:
        f.write(data)
    print("File copied successfully!")
except FileNotFoundError:
    print("Source file not found!")
