# ===== PYTHON BASICS: FUNCTIONS =====

# 1. BASIC FUNCTION
print("=== BASIC FUNCTION ===")

def greet():
    print("Hello, World!")

greet()  # Call the function

# 2. FUNCTION WITH PARAMETERS
print("\n=== FUNCTION WITH PARAMETERS ===")

def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# 3. FUNCTION WITH MULTIPLE PARAMETERS
print("\n=== FUNCTION WITH MULTIPLE PARAMETERS ===")

def add_numbers(a, b):
    result = a + b
    return result

sum_result = add_numbers(5, 3)
print(f"5 + 3 = {sum_result}")

# 4. FUNCTION WITH DEFAULT PARAMETERS
print("\n=== FUNCTION WITH DEFAULT PARAMETERS ===")

def introduce(name, age=18, city="Unknown"):
    print(f"Name: {name}, Age: {age}, City: {city}")

introduce("Alice", 25, "New York")
introduce("Bob", 30)  # city will be "Unknown"
introduce("Charlie")  # age=18, city="Unknown"

# 5. FUNCTION WITH *args (variable number of arguments)
print("\n=== FUNCTION WITH *args ===")

def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum: {sum_all(1, 2, 3)}")
print(f"Sum: {sum_all(10, 20, 30, 40, 50)}")

# 6. FUNCTION WITH **kwargs (keyword arguments)
print("\n=== FUNCTION WITH **kwargs ===")

def print_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="New York")
print_info(product="Laptop", price=1200, quantity=2)

# 7. FUNCTION WITH *args AND **kwargs
print("\n=== FUNCTION WITH *args AND **kwargs ===")

def flexible_function(*args, **kwargs):
    print(f"Positional args: {args}")
    print(f"Keyword args: {kwargs}")

flexible_function(1, 2, 3, name="Alice", age=25)

# 8. RETURN MULTIPLE VALUES
print("\n=== RETURN MULTIPLE VALUES ===")

def divide_and_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide_and_remainder(17, 5)
print(f"17 ÷ 5 = {q} remainder {r}")

# 9. DOCSTRINGS
print("\n=== DOCSTRINGS ===")

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Parameters:
    length (float): The length of the rectangle
    width (float): The width of the rectangle
    
    Returns:
    float: The area of the rectangle
    """
    return length * width

print(f"Area: {calculate_area(5, 4)}")
print(f"Docstring:\n{calculate_area.__doc__}")

# 10. LAMBDA FUNCTIONS (Anonymous functions)
print("\n=== LAMBDA FUNCTIONS ===")

square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

add = lambda x, y: x + y
print(f"Add 3 + 7: {add(3, 7)}")

# Lambda with map()
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")

# Lambda with filter()
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# 11. SCOPE - Local and Global Variables
print("\n=== SCOPE: LOCAL AND GLOBAL ===")

global_var = "I'm global"

def test_scope():
    local_var = "I'm local"
    print(global_var)
    print(local_var)

test_scope()
print(global_var)
# print(local_var)  # This would cause an error - local_var is not defined globally

# 12. USING GLOBAL KEYWORD
print("\n=== USING GLOBAL KEYWORD ===")

counter = 0

def increment():
    global counter
    counter += 1
    return counter

print(f"Counter: {increment()}")
print(f"Counter: {increment()}")
print(f"Counter: {increment()}")

# 13. RECURSIVE FUNCTIONS
print("\n=== RECURSIVE FUNCTIONS ===")

def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")

print("\n--- Functions Complete ---")
