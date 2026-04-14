# Open file in write mode
with open("sample.txt", "w") as f:
    f.write("Hello, this is the first line.\n")
    f.write("Python file handling is easy!\n")


with open("sample.txt", "r") as f:
    content = f.read()   # reads entire file
    print(content)


with open("sample.txt", "r") as f:
    for line in f:
        print(line.strip())   # strip() removes newline

with open("sample.txt", "a") as f:
    f.write("This line is appended.\n")


import os

# Check if file exists
print(os.path.exists("sample.txt"))

# Rename file
os.rename("sample.txt", "myfile.txt")

# Delete file
os.remove("myfile.txt")


try:
    with open("notfound.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File does not exist.")
