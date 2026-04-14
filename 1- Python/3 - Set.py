# Define sets (no duplicates are stored)
word = {'one', 'two', 'three', 'four', 'five', 'one'}
num = {'four', 'five', 'eight', 'nine', 'ten'}

# Length of set (duplicates removed)
print("len(word) →", len(word), '\n')

# Print set (order not guaranteed)
print("word →", word, '\n')

# Add element
word.add('six')
print("word.add('six') →", word, '\n')

# Remove element
word.remove('one')
print("word.remove('one') →", word, '\n')

# Union of sets (all unique elements)
new = word.union(num)
print("word.union(num) →", new, '\n')

# Intersection of sets (common elements)
common = word.intersection(num)
print("word.intersection(num) →", common, '\n')
