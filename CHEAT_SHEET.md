# Python Basics Cheat Sheet

## Quick Reference for Python Fundamentals

---

## 1. VARIABLES & DATA TYPES

```python
# Variables
name = "Alice"
age = 25
height = 5.7
is_active = True

# Data Types
type(name)           # <class 'str'>
type(age)            # <class 'int'>
type(height)         # <class 'float'>
type(is_active)      # <class 'bool'>

# Type Conversion
int("42")            # 42
str(42)              # "42"
float("3.14")        # 3.14
bool(1)              # True
```

---

## 2. OPERATORS

### Arithmetic
```python
10 + 3   # 13
10 - 3   # 7
10 * 3   # 30
10 / 3   # 3.333...
10 // 3  # 3
10 % 3   # 1
10 ** 3  # 1000
```

### Comparison
```python
10 == 10   # True
10 != 5    # True
10 > 5     # True
10 < 5     # False
10 >= 10   # True
10 <= 9    # False
```

### Logical
```python
True and True      # True
True or False      # True
not True           # False
age > 18 and has_id  # Compound condition
```

### Assignment
```python
x = 10
x += 5   # x = 15
x -= 3   # x = 12
x *= 2   # x = 24
x /= 4   # x = 6.0
```

---

## 3. CONTROL FLOW

### If Statements
```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teen")
else:
    print("Child")
```

### For Loop
```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for item in ["a", "b"]:
    print(item)

for i, v in enumerate(list):
    print(i, v)
```

### While Loop
```python
while count < 10:
    print(count)
    count += 1
```

### Loop Control
```python
for i in range(10):
    if i == 5:
        break        # Exit loop
    if i == 3:
        continue     # Skip to next iteration
    print(i)
```

---

## 4. FUNCTIONS

### Basic Function
```python
def greet(name):
    return f"Hello, {name}!"

greet("Alice")   # "Hello, Alice!"
```

### Default Parameters
```python
def greet(name, greeting="Hi"):
    return f"{greeting}, {name}!"

greet("Alice")           # "Hi, Alice!"
greet("Alice", "Hello")  # "Hello, Alice!"
```

### Multiple Parameters
```python
def add(a, b):
    return a + b

result = add(5, 3)  # 8
```

### Variable Arguments
```python
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4, 5)  # 15

def print_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25)
```

### Lambda Functions
```python
square = lambda x: x ** 2
square(5)  # 25

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
```

---

## 5. DATA STRUCTURES

### Lists
```python
fruits = ["apple", "banana", "orange"]
fruits[0]           # "apple"
fruits[-1]          # "orange"
fruits[1:3]         # ["banana", "orange"]
len(fruits)         # 3
"apple" in fruits   # True

fruits.append("grape")
fruits.remove("banana")
fruits.pop()        # Remove last item
fruits.sort()
```

### Tuples
```python
point = (10, 20)
point[0]            # 10
len(point)          # 2
x, y = point        # Unpacking
# Immutable - can't change!
```

### Dictionaries
```python
person = {"name": "Alice", "age": 25}
person["name"]      # "Alice"
person.get("age")   # 25
person.get("city", "Unknown")  # "Unknown"

person["city"] = "NY"  # Add/update
del person["age"]      # Delete
person.keys()       # dict_keys(['name', 'city'])
person.values()     # dict_values(['Alice', 'NY'])
person.items()      # Key-value pairs
```

### Sets
```python
unique = {1, 2, 3, 4}
unique.add(5)       # Add item
unique.remove(3)    # Remove item
{1, 2} | {3, 4}    # Union: {1, 2, 3, 4}
{1, 2} & {2, 3}    # Intersection: {2}
{1, 2} - {2, 3}    # Difference: {1}
```

### Comprehensions
```python
# List
[x**2 for x in range(5)]
[x for x in range(10) if x % 2 == 0]

# Dictionary
{x: x**2 for x in range(5)}

# Set
{x**2 for x in range(5)}
```

---

## 6. STRINGS

### String Operations
```python
text = "Hello World"
text[0]             # "H"
text[-1]            # "d"
text[1:5]           # "ello"
text[::-1]          # "dlroW olleH" (reverse)
len(text)           # 11
```

### String Methods
```python
text.upper()        # "HELLO WORLD"
text.lower()        # "hello world"
text.replace("World", "Python")
text.split()        # ["Hello", "World"]
", ".join(["a", "b", "c"])  # "a, b, c"
text.strip()        # Remove whitespace
text.startswith("Hello")  # True
text.endswith("World")    # True
text.find("World")  # 6
text.count("l")     # 3
```

### String Formatting
```python
name = "Alice"
age = 25

# f-strings
f"Hello {name}, you are {age} years old"

# format()
"Hello {}, you are {} years old".format(name, age)

# % operator
"Hello %s, you are %d years old" % (name, age)
```

---

## 7. FILE HANDLING

### Reading Files
```python
# Read entire file
with open("file.txt", "r") as f:
    content = f.read()

# Read lines
with open("file.txt", "r") as f:
    lines = f.readlines()

# Iterate
with open("file.txt", "r") as f:
    for line in f:
        print(line)
```

### Writing Files
```python
# Write (overwrite)
with open("file.txt", "w") as f:
    f.write("Hello\n")
    f.write("World\n")

# Append
with open("file.txt", "a") as f:
    f.write("Added line\n")
```

---

## 8. ERROR HANDLING

### Try-Except
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid value")
except Exception as e:
    print(f"Error: {e}")
else:
    print("Success!")
finally:
    print("Cleanup")
```

### Raising Exceptions
```python
if age < 0:
    raise ValueError("Age cannot be negative")
```

---

## 9. MODULES & IMPORTS

```python
import math
from math import sqrt, pi
from math import sqrt as square_root
import math as m

math.sqrt(16)       # 4.0
sqrt(16)            # 4.0
square_root(16)     # 4.0
m.sqrt(16)          # 4.0
```

### Common Modules
```python
import random
random.randint(1, 10)
random.choice(["a", "b", "c"])
random.shuffle(list)

import datetime
datetime.datetime.now()
datetime.date.today()

import os
os.getcwd()
os.listdir(".")
os.path.exists("file.txt")

import json
json.dump(data, file)
json.load(file)
```

---

## 10. OBJECT-ORIENTED PROGRAMMING

### Classes
```python
class Dog:
    # Class variable
    species = "Canis familiaris"
    
    # Constructor
    def __init__(self, name, age):
        self.name = name        # Instance variable
        self.age = age
    
    # Method
    def describe(self):
        return f"{self.name} is {self.age} years old"

dog = Dog("Buddy", 3)
dog.describe()      # "Buddy is 3 years old"
Dog.species         # "Canis familiaris"
```

### Inheritance
```python
class Animal:
    def speak(self):
        return "Sound"

class Cat(Animal):
    def speak(self):
        return "Meow"

cat = Cat()
cat.speak()  # "Meow"
```

### Properties
```python
class Person:
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age must be positive")
        self._age = value

person = Person()
person.age = 25
```

---

## COMMON PATTERNS

### Counting Items
```python
items = ["a", "a", "b", "c", "c", "c"]
from collections import Counter
counts = Counter(items)  # Counter({'c': 3, 'a': 2, 'b': 1})
```

### Default Dictionary
```python
from collections import defaultdict
d = defaultdict(list)
d["key"].append("value")  # No KeyError
```

### Sorting
```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
sorted(numbers)              # [1, 1, 2, 3, 4, 5, 6, 9]
sorted(numbers, reverse=True)  # [9, 6, 5, 4, 3, 2, 1, 1]

people = [("Alice", 25), ("Bob", 20)]
sorted(people, key=lambda x: x[1])  # Sort by age
```

### Filtering & Mapping
```python
numbers = [1, 2, 3, 4, 5]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4]
squared = list(map(lambda x: x**2, numbers))         # [1, 4, 9, 16, 25]
```

### Zip & Enumerate
```python
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name}: {age}")

for i, name in enumerate(names):
    print(f"{i}: {name}")
```

---

## USEFUL BUILT-IN FUNCTIONS

```python
len(x)              # Length
type(x)             # Data type
str(x)              # Convert to string
int(x)              # Convert to integer
float(x)            # Convert to float
bool(x)             # Convert to boolean
list(x)             # Convert to list
tuple(x)            # Convert to tuple
dict(x)             # Convert to dictionary
set(x)              # Convert to set

min(x)              # Minimum value
max(x)              # Maximum value
sum(x)              # Sum of values
sorted(x)           # Sort
reversed(x)         # Reverse
any(x)              # True if any element is truthy
all(x)              # True if all elements are truthy

range(10)           # 0-9
range(1, 11)        # 1-10
range(0, 11, 2)     # 0, 2, 4, 6, 8, 10

abs(-5)             # 5
round(3.14159, 2)   # 3.14
pow(2, 3)           # 8
```

---

## COMMON MISTAKES

```python
# ❌ Confusing = and ==
if x = 5:           # SyntaxError
if x == 5:          # Correct

# ❌ Indentation
if x > 5:
print("yes")        # IndentationError

# ❌ Mutable default arguments
def add_item(item, list=[]):  # Dangerous!
    list.append(item)
    return list

def add_item(item, list=None):  # Correct
    if list is None:
        list = []
    list.append(item)
    return list

# ❌ Forgetting colons
if x > 5          # SyntaxError
    print("yes")

if x > 5:         # Correct
    print("yes")

# ❌ Off-by-one errors
for i in range(5):  # 0, 1, 2, 3, 4 (not 5)
    print(i)
```

---

**Master these basics and you're well on your way to Python proficiency! 🐍**
