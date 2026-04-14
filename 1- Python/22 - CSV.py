import csv

# Data to write
rows = [
    ["Name", "Age", "Department"],
    ["Arun", 21, "CSE"],
    ["Kumar", 22, "ECE"],
    ["Divya", 20, "IT"]
]

# Writing to CSV
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("CSV file created successfully!")


import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

import csv

data = [
    {"Name": "Arun", "Age": 21, "Department": "CSE"},
    {"Name": "Kumar", "Age": 22, "Department": "ECE"}
]

with open("students_dict.csv", "w", newline="") as file:
    fieldnames = ["Name", "Age", "Department"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(data)

import csv

with open("students_dict.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Name"], row["Age"])






import csv

file = "st.csv"

# Step 1: Read all rows
rows = []
with open(file, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Step 2: Find the row to update
        if row["name"] == "jaya":
            row["class"] = "ece"   # 👈 update value
        rows.append(row)

# Step 3: Write updated rows back
with open(file, "w", newline="") as f:
    fieldnames = ["name", "age", "class"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Row updated successfully!")

# Check result
with open(file, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
