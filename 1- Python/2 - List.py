word_list = ['one', 'two', 'three']

# Append element
word_list.append('five')
print("word_list.append('five') →", word_list, '\n')

# Insert element at index 3
word_list.insert(3, 'four')
print("word_list.insert(3, 'four') →", word_list, '\n')

# Extend with another list
word_list.extend(['six', 'seven'])
print("word_list.extend(['six', 'seven']) →", word_list, '\n')

# Pop last element
word_list.pop()
print("word_list.pop() →", word_list, '\n')

# Remove by value
word_list.remove('one')
print("word_list.remove('one') →", word_list, '\n')

# Slice (index 1 to 2)
print("word_list[1:3] →", word_list[1:3], '\n')

# Reverse list
word_list.reverse()
print("word_list.reverse() →", word_list, '\n')

# Replace element at index 3
word_list[3] = 'max'
print("word_list[3] = 'max' →", word_list, '\n')

print( word_list.count('one') , '\n')  # count element
print( word_list.index('five') , '\n')  # 


numbers = [5, 2, 9, 1, 5, 6]

# Sort ascending
numbers.sort()
print("numbers.sort() →", numbers, '\n')

# Sort descending
numbers.sort(reverse=True)
print("numbers.sort(reverse=True) →", numbers, '\n')

# Get index of first occurrence of 5
print("numbers.index(5) →", numbers.index(5), '\n')

# Count occurrences of 5
print("numbers.count(5) →", numbers.count(5), '\n')

# Copy list
copy_list = numbers.copy()
print("numbers.copy() →", copy_list, '\n')

# Clear list
numbers.clear()
print("numbers.clear() →", numbers, '\n')
