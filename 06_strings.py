# ===== PYTHON BASICS: STRINGS =====

# 1. STRING BASICS
print("=== STRING BASICS ===")

string1 = "Hello"
string2 = 'World'
string3 = """This is a
multi-line
string"""

print(string1)
print(string2)
print(string3)

# 2. STRING INDEXING AND SLICING
print("\n=== STRING INDEXING AND SLICING ===")

text = "Python"
print(f"First character: {text[0]}")
print(f"Last character: {text[-1]}")
print(f"Slice [1:4]: {text[1:4]}")
print(f"Slice [::2]: {text[::2]}")  # Every second character
print(f"Reverse: {text[::-1]}")

# 3. STRING CONCATENATION
print("\n=== STRING CONCATENATION ===")

first_name = "John"
last_name = "Doe"

# Method 1: Using +
full_name1 = first_name + " " + last_name
print(f"Using +: {full_name1}")

# Method 2: Using f-strings (formatted strings)
full_name2 = f"{first_name} {last_name}"
print(f"Using f-string: {full_name2}")

# Method 3: Using format()
full_name3 = "{} {}".format(first_name, last_name)
print(f"Using format(): {full_name3}")

# Method 4: Using join()
full_name4 = " ".join([first_name, last_name])
print(f"Using join(): {full_name4}")

# 4. STRING FORMATTING
print("\n=== STRING FORMATTING ===")

name = "Alice"
age = 25
salary = 50000.50

# f-strings (Python 3.6+)
print(f"Name: {name}, Age: {age}")
print(f"Salary: ${salary:.2f}")
print(f"Calculation: {age + 5}")

# format()
print("Name: {}, Age: {}".format(name, age))
print("Salary: ${:.2f}".format(salary))

# % operator (older style)
print("Name: %s, Age: %d" % (name, age))

# 5. STRING METHODS
print("\n=== STRING METHODS ===")

text = "Hello World Python"

# Case methods
print(f"Upper: {text.upper()}")
print(f"Lower: {text.lower()}")
print(f"Title: {text.title()}")
print(f"Capitalize: {text.capitalize()}")

# Search methods
print(f"Find 'World': {text.find('World')}")
print(f"Count 'o': {text.count('o')}")
print(f"Starts with 'Hello': {text.startswith('Hello')}")
print(f"Ends with 'Python': {text.endswith('Python')}")

# Replace method
print(f"Replace: {text.replace('World', 'Universe')}")

# Split method
words = text.split()
print(f"Split: {words}")

# Join method
joined = "-".join(words)
print(f"Join with '-': {joined}")

# Strip methods
text_with_spaces = "  Hello World  "
print(f"Strip: '{text_with_spaces.strip()}'")
print(f"Lstrip: '{text_with_spaces.lstrip()}'")
print(f"Rstrip: '{text_with_spaces.rstrip()}'")

# 6. STRING METHODS CONTINUED
print("\n=== MORE STRING METHODS ===")

text = "Python123"
print(f"Is alpha: {text.isalpha()}")  # All characters are alphabetic
print(f"Is digit: {text.isdigit()}")  # All characters are digits
print(f"Is alnum: {text.isalnum()}")  # All characters are alphanumeric
print(f"Is space: {'   '.isspace()}")  # All characters are whitespace

# 7. ESCAPE SEQUENCES
print("\n=== ESCAPE SEQUENCES ===")

print("Line 1\nLine 2")  # \n = newline
print("Tab\tSeparated")  # \t = tab
print("Quote: \"Hello\"")  # \" = double quote
print("Backslash: \\")  # \\ = backslash
print("Single quote: \'")  # \' = single quote

# 8. RAW STRINGS
print("\n=== RAW STRINGS ===")

# Regular string with escape sequences
regular = "C:\\Users\\name\\file.txt"
print(f"Regular: {regular}")

# Raw string (r prefix)
raw = r"C:\Users\name\file.txt"
print(f"Raw: {raw}")

# 9. STRING IMMUTABILITY
print("\n=== STRING IMMUTABILITY ===")

original = "Hello"
modified = original.replace("l", "L")

print(f"Original: {original}")  # Unchanged
print(f"Modified: {modified}")  # New string

# 10. STRING LENGTH
print("\n=== STRING LENGTH ===")

text = "Python"
print(f"Length of '{text}': {len(text)}")
print(f"Character count: {len('Hello World')}")

# 11. CHARACTER IN STRING
print("\n=== CHARACTER IN STRING ===")

text = "Python Programming"
print(f"'P' in text: {'P' in text}")
print(f"'x' in text: {'x' in text}")
print(f"'Python' in text: {'Python' in text}")

print("\n--- Strings Complete ---")
