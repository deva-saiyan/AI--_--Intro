word = "i am full stack developer "

# Length of string (includes spaces)
print("len(word) →", len(word), '\n')   

# Type of variable
print("type(word) →", type(word), '\n')  

# Convert to uppercase
print("word.upper() →", word.upper(), '\n')  

# Capitalize only first character
print("word.capitalize() →", word.capitalize(), '\n')  

# Capitalize first letter of each word
print("word.title() →", word.title(), '\n')  

# Replace substring
print("Replace substring", word.replace('full stack', 'AI'), '\n')  

# Substring slicing
print("word[1:4] →", word[1:4], '\n')  

# Reverse string
print("word[::-1] →", word[::-1], '\n')  

# Reverse order of words
print("' '.join(word.split()[::-1]) →", ' '.join(word.split()[::-1]), '\n')  



# Check start & end
print("word.startswith('i') →", word.startswith("i"), '\n')   
print("word.endswith('developer') →", word.endswith("developer"), '\n')  

# Count occurrences
print("word.count('a') →", word.count("a"), '\n')  

# Find & Index
print("word.find('full') →", word.find("full"), '\n')  
print("word.index('stack') →", word.index("stack"), '\n')  

# Split words
print("word.split() →", word.split(), '\n')  

# Center align
print("word.center(40, '-') →", word.center(40, "-"), '\n')  

# Swap upper ↔ lower
print("word.swapcase() →", word.swapcase(), '\n')  

# Digits & Alphabets
num = "12345"
print("num.isdigit() →", num.isdigit(), '\n')  
print("'Python'.isalpha() →", "Python".isalpha(), '\n')  

# Lower & Title checks
print("word.islower() →", word.islower(), '\n')  
print("word.istitle() →", word.istitle(), '\n')  

# Remove suffix
print("word.removesuffix(' ') →", word.removesuffix(" "), '\n')  



# ----------- MULTILINE STRING EXAMPLE -------------
name = '''              iam          the             hero     of
hidden         leff                        '''

# Length of string
print("len(name) →", len(name), '\n')  

# Strip spaces
print("name.strip() →", name.strip(), '\n')  

# Left & Right strip
print("len(name.lstrip()) →", len(name.lstrip()), '\n')  
print("len(name.rstrip()) →", len(name.rstrip()), '\n')  

# Count only characters (ignore spaces & newlines)
only_chars = name.replace(" ", "").replace("\n", "")
print("len(name.replace(' ', '').replace('\\n', '')) →", len(only_chars), '\n')

# Alternative method
only_chars2 = ''.join(name.split())
print("len(''.join(name.split())) →", len(only_chars2), '\n')

# Word count
print("len(name.split()) →", len(name.split()), '\n')


print(word.split())