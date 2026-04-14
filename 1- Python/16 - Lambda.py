# lambda_examples.py

# Example 1: Basic lambda
square = lambda x: x * x
print("Square of 5:", square(5))

# Example 2: Lambda with two arguments
add = lambda a, b: a + b
print("Sum of 10 and 20:", add(10, 20))

# Example 3: Using lambda with sort
fruits = [(3, 'banana'), (1, 'apple'), (2, 'cherry')]
fruits.sort(key=lambda x: x[1])  # Sort by fruit name
print("Sorted fruits by name:", fruits)

# Example 4: Using lambda with map
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda n: n ** 2, nums))
print("Squares:", squares)

# Example 5: Using lambda with filter
evens = list(filter(lambda n: n % 2 == 0, nums))
print("Even numbers:", evens)

# Example 6: Using lambda with reduce
from functools import reduce
product = reduce(lambda x, y: x * y, nums)
print("Product of all numbers:", product)


# lambda_examples.py
from functools import reduce

# ----------------------------
# 1. Basic Math Lambdas
# ----------------------------
square = lambda x: x * x
cube = lambda x: x ** 3
add = lambda a, b: a + b
sub = lambda a, b: a - b
mul = lambda a, b: a * b

print("Square of 5:", square(5))
print("Cube of 3:", cube(3))
print("Add 10 + 20:", add(10, 20))
print("Subtract 50 - 15:", sub(50, 15))
print("Multiply 7 * 8:", mul(7, 8))

# ----------------------------
# 2. Conditional Lambda
# ----------------------------
is_even = lambda x: "Even" if x % 2 == 0 else "Odd"
print("10 is:", is_even(10))
print("7 is:", is_even(7))

# ----------------------------
# 3. Sorting with Lambda
# ----------------------------
fruits = [("apple", 3), ("banana", 1), ("cherry", 2)]
fruits_sorted = sorted(fruits, key=lambda x: x[1])  # sort by quantity
print("Fruits sorted by quantity:", fruits_sorted)

# ----------------------------
# 4. Map Example
# ----------------------------
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda n: n ** 2, nums))
cubes = list(map(lambda n: n ** 3, nums))
print("Squares:", squares)
print("Cubes:", cubes)

# ----------------------------
# 5. Filter Example
# ----------------------------
evens = list(filter(lambda n: n % 2 == 0, nums))
odds = list(filter(lambda n: n % 2 != 0, nums))
print("Even numbers:", evens)
print("Odd numbers:", odds)

# ----------------------------
# 6. Reduce Example
# ----------------------------
sum_all = reduce(lambda x, y: x + y, nums)
product_all = reduce(lambda x, y: x * y, nums)
print("Sum of all numbers:", sum_all)
print("Product of all numbers:", product_all)

# ----------------------------
# 7. Lambda inside another function
# ----------------------------
def power_func(n):
    return lambda x: x ** n

square_func = power_func(2)
cube_func = power_func(3)
print("Square of 6 using nested lambda:", square_func(6))
print("Cube of 2 using nested lambda:", cube_func(2))

# ----------------------------
# 8. Lambda in Dictionary
# ----------------------------
operations = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b,
    "div": lambda a, b: a / b if b != 0 else "undefined"
}
print("Operation add(10, 5):", operations["add"](10, 5))
print("Operation mul(7, 6):", operations["mul"](7, 6))

# ----------------------------
# 9. Lambda for Sorting Strings
# ----------------------------
names = ["Deva", "Arun", "Vikram", "Bala"]
names_sorted = sorted(names, key=lambda s: len(s))
print("Names sorted by length:", names_sorted)

# ----------------------------
# 10. Lambda with List Comprehension
# ----------------------------
double_evens = [(lambda x: x * 2)(n) for n in range(10) if n % 2 == 0]
print("Double of even numbers (0-9):", double_evens)
