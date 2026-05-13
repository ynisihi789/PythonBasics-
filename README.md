# Python Basics Learning Guide

Welcome to the Python Basics Learning Guide! This folder contains comprehensive examples and tutorials covering all the fundamental concepts of Python programming.

## 📚 Contents

### 1. **Variables and Data Types** (`01_variables_and_data_types.py`)
- Understanding variables
- Data types: int, float, string, boolean
- Type conversion
- Naming conventions

**Key Concepts:**
```python
name = "Alice"          # String
age = 25               # Integer
height = 5.7           # Float
is_student = True      # Boolean
```

### 2. **Operators** (`02_operators.py`)
- Arithmetic operators (+, -, *, /, //, %, **)
- Assignment operators (=, +=, -=, etc.)
- Comparison operators (==, !=, >, <, >=, <=)
- Logical operators (and, or, not)
- Identity operators (is, is not)
- Membership operators (in, not in)

**Key Concepts:**
```python
result = 10 + 5        # Arithmetic
x += 3                 # Assignment
age > 18               # Comparison
is_adult and has_id    # Logical
```

### 3. **Control Flow** (`03_control_flow.py`)
- if, elif, else statements
- for loops with range() and iterables
- while loops
- break and continue statements
- for-else and while-else
- Loop control flow

**Key Concepts:**
```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

for i in range(5):
    print(i)

while count < 10:
    count += 1
```

### 4. **Functions** (`04_functions.py`)
- Function definition and calling
- Parameters and arguments
- Default parameters
- *args (variable positional arguments)
- **kwargs (variable keyword arguments)
- Return values
- Lambda functions
- Scope and global variables
- Recursive functions

**Key Concepts:**
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def sum_all(*numbers):
    return sum(numbers)

square = lambda x: x ** 2
```

### 5. **Data Structures** (`05_data_structures.py`)
- Lists: ordered, mutable sequences
- Tuples: ordered, immutable sequences
- Dictionaries: key-value pairs
- Sets: unordered, unique values
- List/dict/set comprehensions
- Indexing and slicing

**Key Concepts:**
```python
fruits = ["apple", "banana"]                 # List
coordinates = (10, 20)                       # Tuple
person = {"name": "Alice", "age": 25}        # Dictionary
unique = {1, 2, 3}                           # Set
squares = [x**2 for x in range(5)]          # Comprehension
```

### 6. **Strings** (`06_strings.py`)
- String creation and literals
- Indexing and slicing
- String concatenation and formatting
- f-strings
- String methods
- Escape sequences
- String immutability

**Key Concepts:**
```python
text = "Hello, World"
print(text[0])              # Indexing
print(text[1:5])            # Slicing
print(f"Hello, {name}")     # f-string
print(text.upper())         # Method
print(text.replace("l", "L"))
```

### 7. **File Handling** (`07_file_handling.py`)
- Reading files (read, readline, readlines)
- Writing files (write, append)
- File modes (r, w, a, r+)
- Working with paths
- Checking file existence
- Working with JSON files
- File and directory operations

**Key Concepts:**
```python
with open("file.txt", "r") as file:
    content = file.read()

with open("file.txt", "w") as file:
    file.write("Hello")

import json
data = {"name": "Alice"}
json.dump(data, file)
```

### 8. **Error Handling** (`08_error_handling.py`)
- try-except blocks
- Handling specific exceptions
- Multiple except blocks
- else and finally blocks
- Raising exceptions
- Custom exceptions
- Exception hierarchy

**Key Concepts:**
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"Error: {e}")
finally:
    print("Cleanup")
```

### 9. **Modules and Imports** (`09_modules_and_imports.py`)
- Importing modules
- Importing specific functions
- Aliasing imports
- Standard library modules
- Creating custom modules
- Common modules: math, random, datetime, os, sys, json, re

**Key Concepts:**
```python
import math
from math import sqrt, pi
import math as m
from datetime import datetime

result = math.sqrt(16)
```

### 10. **Object-Oriented Programming** (`10_object_oriented_programming.py`)
- Classes and objects
- Instance and class variables
- Methods and constructors
- Inheritance
- Super() function
- Multiple inheritance
- Property decorators
- Special methods (dunder methods)
- Encapsulation
- Abstract classes

**Key Concepts:**
```python
class Dog:
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def describe(self):
        return f"{self.name} is {self.age} years old"

dog = Dog("Buddy", 3)
print(dog.describe())
```

## 🚀 How to Use This Guide

### For Beginners:
1. Start with **01_variables_and_data_types.py**
2. Progress through the files sequentially (1-10)
3. Run each file: `python filename.py`
4. Modify examples and experiment

### For Specific Topics:
- Jump to any file that interests you
- Each file is self-contained with explanations
- Comments explain each concept

### Practice Exercises:
Try these after each section:
- **Variables**: Create variables for your personal info, print them
- **Operators**: Calculate complex mathematical expressions
- **Control Flow**: Write programs that use nested loops and conditions
- **Functions**: Create functions that solve real problems
- **Data Structures**: Organize related data using appropriate structures
- **Strings**: Parse and format text data
- **Files**: Write and read data from files
- **Errors**: Add error handling to your programs
- **Modules**: Use modules to simplify your code
- **OOP**: Create classes for real-world objects

## 💡 Python Tips and Best Practices

### Naming Conventions
```python
variable_name = 10         # snake_case for variables
CONSTANT_VALUE = 100       # UPPER_CASE for constants
ClassName = type('', (),{}) # PascalCase for classes
function_name = lambda x: x # snake_case for functions
```

### Code Style (PEP 8)
- Use 4 spaces for indentation (not tabs)
- Maximum line length: 79 characters
- Use meaningful variable names
- Add comments for complex logic
- Use blank lines to separate functions/classes

### Common Mistakes to Avoid
```python
# ❌ Wrong
x=10
y=x+5
z=y*2
print(z)

# ✅ Correct
result_value = 10
calculated_value = result_value + 5
final_result = calculated_value * 2
print(final_result)
```

## 📖 Additional Resources

### Python Official Documentation
- https://docs.python.org/3/

### Topics to Explore Next
- Decorators and metaprogramming
- Context managers
- Generators and iterators
- Asynchronous programming
- Testing (unittest, pytest)
- Virtual environments
- Package management (pip)
- Web frameworks (Flask, Django)
- Data analysis (pandas, NumPy)

## 🎯 Learning Path

```
Beginner → Intermediate → Advanced

01-02 Basics (Variables, Operators)
   ↓
03-04 Logic (Control Flow, Functions)
   ↓
05-06 Data (Data Structures, Strings)
   ↓
07-08 Real-world (Files, Error Handling)
   ↓
09-10 Advanced (Modules, OOP)
   ↓
Combine all concepts in projects!
```

## 📝 Quick Reference

### Common Data Types
| Type | Example | Mutable? |
|------|---------|----------|
| int | 42 | No |
| float | 3.14 | No |
| str | "hello" | No |
| list | [1, 2] | Yes |
| tuple | (1, 2) | No |
| dict | {"a": 1} | Yes |
| set | {1, 2} | Yes |
| bool | True | No |

### File Modes
| Mode | Purpose |
|------|---------|
| 'r' | Read (default) |
| 'w' | Write (overwrites) |
| 'a' | Append |
| 'r+' | Read and write |
| 'b' | Binary (e.g., 'rb') |

### Exception Types
| Exception | Cause |
|-----------|-------|
| SyntaxError | Invalid syntax |
| TypeError | Wrong data type |
| ValueError | Wrong value |
| KeyError | Key not found |
| IndexError | Index out of range |
| FileNotFoundError | File not found |
| ZeroDivisionError | Division by zero |

## ✨ Getting Help

### Debugging Tips
```python
# 1. Use print() to check values
print(f"Variable x: {x}")

# 2. Use type() to check data type
print(f"Type of x: {type(x)}")

# 3. Use dir() to see available methods
print(dir(my_list))

# 4. Use help() for documentation
help(my_function)

# 5. Use try-except for error details
try:
    # code
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
```

---

**Happy Learning! 🎓**

Remember: The best way to learn programming is by doing. Don't just read the code—run it, modify it, and experiment!

