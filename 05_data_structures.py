# ===== PYTHON BASICS: DATA STRUCTURES =====

# 1. LISTS - Mutable, ordered collection
print("=== LISTS ===")

fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print(f"Fruits: {fruits}")
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")

# List slicing
print(f"Slice [1:3]: {fruits[1:3]}")
print(f"Slice [:2]: {fruits[:2]}")
print(f"Slice [1:]: {fruits[1:]}")

# List methods
fruits.append("grape")
print(f"After append: {fruits}")

fruits.insert(1, "kiwi")
print(f"After insert: {fruits}")

fruits.remove("banana")
print(f"After remove: {fruits}")

popped = fruits.pop()
print(f"After pop: {fruits}, Popped: {popped}")

fruits.sort()
print(f"Sorted: {fruits}")

print(f"Length: {len(fruits)}")
print(f"'apple' in fruits: {'apple' in fruits}")

# 2. TUPLES - Immutable, ordered collection
print("\n=== TUPLES ===")

coordinates = (10, 20)
person = ("Alice", 25, "Engineer")

print(f"Coordinates: {coordinates}")
print(f"X: {coordinates[0]}, Y: {coordinates[1]}")

# Unpacking tuples
name, age, job = person
print(f"Name: {name}, Age: {age}, Job: {job}")

# Tuples are immutable (can't change them)
# coordinates[0] = 15  # This would cause an error
print(f"Tuple length: {len(person)}")
print(f"Count 'Alice': {person.count('Alice')}")

# 3. DICTIONARIES - Key-value pairs
print("\n=== DICTIONARIES ===")

person_dict = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "job": "Engineer"
}

print(f"Person: {person_dict}")
print(f"Name: {person_dict['name']}")
print(f"Age: {person_dict.get('age')}")
print(f"Country: {person_dict.get('country', 'Unknown')}")  # With default

# Adding and updating
person_dict["email"] = "alice@example.com"
person_dict["age"] = 26
print(f"Updated: {person_dict}")

# Removing
del person_dict["email"]
person_dict.pop("city")
print(f"After removal: {person_dict}")

# Dictionary methods
print(f"Keys: {person_dict.keys()}")
print(f"Values: {person_dict.values()}")
print(f"Items: {person_dict.items()}")

# Iterating through dictionary
for key, value in person_dict.items():
    print(f"{key}: {value}")

# 4. SETS - Unordered, unique collection
print("\n=== SETS ===")

numbers_set = {1, 2, 3, 4, 5}
unique_numbers = set([1, 2, 2, 3, 3, 3, 4])

print(f"Set: {numbers_set}")
print(f"Unique from list: {unique_numbers}")

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")

# Add and remove
numbers_set.add(6)
print(f"After add: {numbers_set}")

numbers_set.remove(6)
print(f"After remove: {numbers_set}")

# 5. LIST COMPREHENSIONS
print("\n=== LIST COMPREHENSIONS ===")

# Simple list comprehension
squares = [x ** 2 for x in range(1, 6)]
print(f"Squares 1-5: {squares}")

# List comprehension with condition
evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers 1-10: {evens}")

# Nested list comprehension
matrix = [[i + j for j in range(3)] for i in range(3)]
print(f"Matrix:\n{matrix}")

# 6. DICTIONARY COMPREHENSION
print("\n=== DICTIONARY COMPREHENSION ===")

square_dict = {x: x ** 2 for x in range(1, 6)}
print(f"Square dict: {square_dict}")

# Dictionary comprehension with condition
even_squares = {x: x ** 2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares dict: {even_squares}")

# 7. SET COMPREHENSION
print("\n=== SET COMPREHENSION ===")

unique_squares = {x ** 2 for x in range(-3, 4)}
print(f"Unique squares: {unique_squares}")

# 8. DATA STRUCTURE COMPARISON
print("\n=== DATA STRUCTURE COMPARISON ===")
print("List: [1, 2, 3] - mutable, ordered, allows duplicates")
print("Tuple: (1, 2, 3) - immutable, ordered, allows duplicates")
print("Set: {1, 2, 3} - mutable, unordered, unique only")
print("Dict: {'a': 1, 'b': 2} - mutable, ordered (3.7+), key-value pairs")

print("\n--- Data Structures Complete ---")
