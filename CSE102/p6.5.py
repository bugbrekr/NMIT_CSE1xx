# Date: 09/03/2026
# 6.4 Search in File

try:
    with (
        open(input("Enter file 1: ")) as f1,
        open(input("Enter file 2: ")) as f2,
        open(input("Enter output file: "), "w") as out
    ):
        out.write(f1.read())
        out.write("\n")
        out.write(f2.read())
    print("Files merged successfully.")
except FileNotFoundError:
    print("One or more source files not found!")