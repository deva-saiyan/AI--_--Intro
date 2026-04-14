num = [1,2,3,4,5,6,7,8,9]

# Loop through list
for i in num:
    print(i)
# → prints numbers 1 to 9


# Loop using range()
for i in range(11):
    print(i)
# → prints numbers 0 to 10


# Loop fixed number of times
for i in range(4):
    print('ok', i)
# → prints "ok 0", "ok 1", "ok 2", "ok 3"


# Nested loop (loop inside loop)
for i in num:
    for j in range(5):
        print('i =', i, 'j =', j)
# → prints all (i,j) combinations where i ∈ num and j ∈ 0..4


# Loop with step
for i in range(2, 21, 2):   # start=2, stop=21, step=2
    print("Even:", i)


# Loop in reverse order
for i in range(10, 0, -1):
    print("Reverse:", i)


# Loop with index (using enumerate)
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print("Index:", index, "Fruit:", fruit)


# Loop over dictionary
student = {"name": "deva", "age": 23, "course": "python"}
for key, value in student.items():
    print(key, ":", value)


# Using break (stop loop early)
for i in range(10):
    if i == 5:
        break
    print("Break Example:", i)


# Using continue (skip iteration)
for i in range(10):
    if i % 2 == 0:
        continue
    print("Continue Example:", i)
