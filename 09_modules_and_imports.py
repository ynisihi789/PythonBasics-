# ===== PYTHON BASICS: MODULES AND IMPORTS =====

# 1. IMPORTING STANDARD LIBRARY MODULES
print("=== IMPORTING MODULES ===")

# Import entire module
import math
print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Ceiling of 3.2: {math.ceil(3.2)}")
print(f"Floor of 3.9: {math.floor(3.9)}")

# 2. IMPORTING SPECIFIC FUNCTIONS
print("\n=== IMPORTING SPECIFIC FUNCTIONS ===")

from math import sqrt, pi, pow
print(f"Using sqrt: {sqrt(25)}")
print(f"Using pi: {pi}")
print(f"Using pow: {pow(2, 3)}")

# 3. ALIASING IMPORTS
print("\n=== ALIASING IMPORTS ===")

import math as m
print(f"Math module alias: {m.sqrt(9)}")

from math import sqrt as square_root
print(f"Function alias: {square_root(16)}")

# 4. IMPORTING ALL (NOT RECOMMENDED)
print("\n=== IMPORT EVERYTHING (NOT RECOMMENDED) ===")

# Avoid: from math import *
# This can cause naming conflicts

# 5. CHECKING AVAILABLE ATTRIBUTES
print("\n=== CHECKING MODULE CONTENTS ===")

import random
available_items = [item for item in dir(random) if not item.startswith('_')]
print(f"First 10 items in random module: {available_items[:10]}")

# 6. RANDOM MODULE
print("\n=== RANDOM MODULE ===")

import random

# Random float between 0 and 1
print(f"Random float: {random.random()}")

# Random integer in range
print(f"Random int 1-10: {random.randint(1, 10)}")

# Random choice from list
fruits = ["apple", "banana", "orange"]
print(f"Random fruit: {random.choice(fruits)}")

# Shuffle list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled: {numbers}")

# Sample from list
print(f"Random sample of 2 fruits: {random.sample(fruits, 2)}")

# 7. DATETIME MODULE
print("\n=== DATETIME MODULE ===")

from datetime import datetime, timedelta, date

# Current date and time
now = datetime.now()
print(f"Current datetime: {now}")

# Current date only
today = date.today()
print(f"Today: {today}")

# Creating specific datetime
specific_date = datetime(2025, 12, 25, 10, 30, 0)
print(f"Specific datetime: {specific_date}")

# Time difference
future = now + timedelta(days=7)
print(f"7 days from now: {future}")

past = now - timedelta(hours=24)
print(f"24 hours ago: {past}")

# 8. STRING MODULE
print("\n=== STRING MODULE ===")

import string

print(f"Digits: {string.digits}")
print(f"Lowercase: {string.ascii_lowercase}")
print(f"Uppercase: {string.ascii_uppercase}")
print(f"Punctuation: {string.punctuation}")

# 9. COLLECTIONS MODULE
print("\n=== COLLECTIONS MODULE ===")

from collections import Counter, defaultdict

# Counter - count occurrences
text = "hello world"
char_count = Counter(text)
print(f"Character count: {char_count}")

# defaultdict - dictionary with default values
dd = defaultdict(int)
dd['a'] += 1
dd['b'] += 2
print(f"Defaultdict: {dict(dd)}")

# 10. JSON MODULE
print("\n=== JSON MODULE ===")

import json

# Convert Python object to JSON string
data = {"name": "Alice", "age": 25}
json_string = json.dumps(data)
print(f"JSON string: {json_string}")

# Convert JSON string back to Python object
parsed = json.loads(json_string)
print(f"Parsed: {parsed}")

# 11. ITERTOOLS MODULE
print("\n=== ITERTOOLS MODULE ===")

from itertools import count, repeat, cycle, combinations, permutations

# Combinations
items = [1, 2, 3]
combos = list(combinations(items, 2))
print(f"Combinations of {items} (2): {combos}")

# Permutations
perms = list(permutations(items, 2))
print(f"Permutations of {items} (2): {perms}")

# Repeat
print(f"Repeat 'x' 3 times: {list(repeat('x', 3))}")

# 12. OS MODULE
print("\n=== OS MODULE ===")

import os

# Current working directory
cwd = os.getcwd()
print(f"Current working directory: {cwd}")

# Environment variables
print(f"PATH set: {'PATH' in os.environ}")

# List directory
files = os.listdir(".")
print(f"Files in current directory: {files[:3] if len(files) > 3 else files}")

# 13. SYS MODULE
print("\n=== SYS MODULE ===")

import sys

print(f"Python version: {sys.version}")
print(f"Platform: {sys.platform}")
print(f"Executable: {sys.executable}")

# 14. RE MODULE (Regular Expressions)
print("\n=== RE MODULE ===")

import re

text = "My phone is 123-456-7890"

# Search for pattern
match = re.search(r'\d{3}-\d{3}-\d{4}', text)
if match:
    print(f"Found phone number: {match.group()}")

# Replace pattern
replaced = re.sub(r'\d', 'X', text)
print(f"Numbers replaced: {replaced}")

# Find all matches
text2 = "apple orange apple banana apple"
fruits = re.findall(r'apple', text2)
print(f"Found 'apple' {len(fruits)} times")

# 15. CREATING YOUR OWN MODULE
print("\n=== CREATING MODULES ===")

print("""
To create a module:
1. Create a .py file with functions/classes
2. Save it in the same directory or in PYTHONPATH
3. Import it using: import module_name
   or: from module_name import function_name

Example:
# my_module.py
def greet(name):
    return f"Hello, {name}"

# main.py
import my_module
print(my_module.greet("Alice"))
""")

# 16. CHECKING MODULE LOCATION
print("\n=== MODULE LOCATION ===")

import urllib.request
print(f"urllib.request location: {urllib.request.__file__}")

print("\n--- Modules and Imports Complete ---")
