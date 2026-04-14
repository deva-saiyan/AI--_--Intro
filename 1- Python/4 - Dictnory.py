student = {
    'name': 'deva',
    'age': 23,
    'status': 'failure'
}

print("Original Dictionary:", student, '\n')

# Show all keys, values, items
print("student.keys() →", student.keys(), '\n')
print("student.values() →", student.values(), '\n')
print("student.items() →", student.items(), '\n')

# Access values
print("student['name'] →", student['name'], '\n')
print("student.get('status') →", student.get('status'), '\n')

# Update value
student['name'] = 'raj'
print("student['name'] = 'raj' →", student, '\n')

# Add new key-value pairs
student.update({'course': 'cse', 'location': 'trichy'})
print("student.update({'course':'cse','location':'trichy'}) →", student, '\n')

# Remove last inserted item
student.popitem()
print("student.popitem() →", student, '\n')

# Remove specific key
student.pop('course')
print("student.pop('course') →", student, '\n')

# ---------------- EXTRA METHODS ----------------
# Copy dictionary
copy_student = student.copy()
print("student.copy() →", copy_student, '\n')

# Clear dictionary
temp = student.copy()
temp.clear()
print("student.clear() →", temp, '\n')

# Fromkeys (create dict with default values)
new_dict = dict.fromkeys(['a', 'b', 'c'], 1)
print("dict.fromkeys(['a','b','c'], 0) →", new_dict, '\n')

# Setdefault (get value, if not found insert with default)
print("student.setdefault('city', 'chennai') →", student.setdefault('city', 'chennai'), '\n')
print("After setdefault →", student, '\n')
