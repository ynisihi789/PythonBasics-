# ===== PYTHON BASICS: OPERATORS =====

# 1. ARITHMETIC OPERATORS
print("=== ARITHMETIC OPERATORS ===")
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulo: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# 2. ASSIGNMENT OPERATORS
print("\n=== ASSIGNMENT OPERATORS ===")
x = 5
print(f"x = {x}")

x += 3  # x = x + 3
print(f"After x += 3: {x}")

x -= 2  # x = x - 2
print(f"After x -= 2: {x}")

x *= 2  # x = x * 2
print(f"After x *= 2: {x}")

x /= 4  # x = x / 4
print(f"After x /= 4: {x}")

# 3. COMPARISON OPERATORS
print("\n=== COMPARISON OPERATORS ===")
num1 = 15
num2 = 10

print(f"{num1} == {num2}: {num1 == num2}")  # Equal to
print(f"{num1} != {num2}: {num1 != num2}")  # Not equal to
print(f"{num1} > {num2}: {num1 > num2}")    # Greater than
print(f"{num1} < {num2}: {num1 < num2}")    # Less than
print(f"{num1} >= {num2}: {num1 >= num2}")  # Greater than or equal
print(f"{num1} <= {num2}: {num1 <= num2}")  # Less than or equal

# 4. LOGICAL OPERATORS
print("\n=== LOGICAL OPERATORS ===")
p = True
q = False

print(f"True and False: {p and q}")  # AND
print(f"True or False: {p or q}")    # OR
print(f"not True: {not p}")          # NOT

# Real-world example
age = 25
is_student = True
can_vote = age >= 18 and not is_student
print(f"Can vote and is not student: {can_vote}")

# 5. IDENTITY OPERATORS
print("\n=== IDENTITY OPERATORS ===")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 == list2: {list1 == list2}")  # Same value
print(f"list1 is list2: {list1 is list2}")  # Same object
print(f"list1 is list3: {list1 is list3}")  # Same object

# 6. MEMBERSHIP OPERATORS
print("\n=== MEMBERSHIP OPERATORS ===")
fruits = ["apple", "banana", "orange"]

print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'grape' in fruits: {'grape' in fruits}")
print(f"'grape' not in fruits: {'grape' not in fruits}")

print("\n--- Operators Complete ---")
