# ------------------ IF STATEMENT EXAMPLES ------------------

x = 10

# Basic if
if x > 5:
    print("x is greater than 5\n")

# if - else
x = 3
if x > 5:
    print("x is greater than 5\n")
else:
    print("x is not greater than 5\n")

# if - elif - else
marks = 75
if marks >= 90:
    print("Grade A\n")
elif marks >= 70:
    print("Grade B\n")
elif marks >= 50:
    print("Grade C\n")
else:
    print("Fail\n")

# Nested if
x = 20
if x > 10:
    print("x is greater than 10")
    if x > 15:
        print("x is also greater than 15\n")

# Single line if
x = 10
if x == 10: print("x is 10\n")

# Single line if-else
age = 18
print("Adult\n") if age >= 18 else print("Minor\n")

# Using logical operators
num = 7
if num > 0 and num % 2 == 1:
    print(num, "is a positive odd number\n")

# Real-life example: even/odd
num = 12
if num % 2 == 0:
    print(num, "is Even\n")
else:
    print(num, "is Odd\n")

# Real-life example: simple login check
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful\n")
else:
    print("Login failed\n")
