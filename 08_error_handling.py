# ===== PYTHON BASICS: ERROR HANDLING =====

# 1. TRY-EXCEPT BLOCKS
print("=== TRY-EXCEPT BASICS ===")

try:
    result = 10 / 2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero")

# 2. CATCHING SPECIFIC EXCEPTIONS
print("\n=== CATCHING SPECIFIC EXCEPTIONS ===")

try:
    result = 10 / 0  # This will raise an error
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# 3. MULTIPLE EXCEPT BLOCKS
print("\n=== MULTIPLE EXCEPT BLOCKS ===")

try:
    value = int("abc")  # This will raise a ValueError
except ValueError:
    print("Error: Could not convert string to integer")
except ZeroDivisionError:
    print("Error: Division by zero")

# 4. GENERIC EXCEPTION HANDLING
print("\n=== GENERIC EXCEPTION HANDLING ===")

try:
    numbers = [1, 2, 3]
    print(numbers[10])  # IndexError
except Exception as e:
    print(f"An error occurred: {e}")
    print(f"Error type: {type(e)}")

# 5. ELSE BLOCK
print("\n=== TRY-EXCEPT-ELSE ===")

try:
    num = 20
    result = num / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(f"Division successful: {result}")

# 6. FINALLY BLOCK
print("\n=== FINALLY BLOCK ===")

try:
    file = open("test.txt", "w")
    file.write("Test content")
except IOError:
    print("Error: Could not create file")
finally:
    # This always executes
    if 'file' in locals():
        file.close()
    print("Finally block executed (cleanup)")

# 7. RAISING EXCEPTIONS
print("\n=== RAISING EXCEPTIONS ===")

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 18:
        raise ValueError("Must be 18 or older")
    print(f"Age {age} is valid")

try:
    check_age(25)
except ValueError as e:
    print(f"Error: {e}")

try:
    check_age(-5)
except ValueError as e:
    print(f"Error: {e}")

# 8. CUSTOM EXCEPTIONS
print("\n=== CUSTOM EXCEPTIONS ===")

class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Not enough funds")
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(150)
except InsufficientFundsError as e:
    print(f"Bank Error: {e}")

# 9. EXCEPTION HIERARCHY
print("\n=== EXCEPTION HIERARCHY ===")

print("Common built-in exceptions:")
print("- SyntaxError: Invalid syntax")
print("- TypeError: Wrong data type")
print("- ValueError: Wrong value")
print("- KeyError: Key not found in dictionary")
print("- IndexError: Index out of range")
print("- FileNotFoundError: File not found")
print("- ZeroDivisionError: Division by zero")
print("- AttributeError: Attribute not found")

# 10. HANDLING DIFFERENT EXCEPTIONS
print("\n=== HANDLING DIFFERENT EXCEPTION TYPES ===")

test_cases = [
    ("division", lambda: 10 / 0),
    ("index", lambda: [1, 2, 3][10]),
    ("key", lambda: {"a": 1}["b"]),
    ("type", lambda: int("abc")),
    ("attribute", lambda: [].invalid_method()),
]

for test_name, test_func in test_cases:
    try:
        test_func()
    except ZeroDivisionError:
        print(f"[{test_name}] ZeroDivisionError caught")
    except IndexError:
        print(f"[{test_name}] IndexError caught")
    except KeyError:
        print(f"[{test_name}] KeyError caught")
    except ValueError:
        print(f"[{test_name}] ValueError caught")
    except AttributeError:
        print(f"[{test_name}] AttributeError caught")
    except Exception as e:
        print(f"[{test_name}] {type(e).__name__} caught")

# 11. BEST PRACTICES
print("\n=== ERROR HANDLING BEST PRACTICES ===")

def safe_divide(a, b):
    """Safely divide two numbers with error handling"""
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    except TypeError:
        print("Arguments must be numbers")
        return None
    else:
        return result
    finally:
        print("Division attempt completed")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("10", 2))

print("\n--- Error Handling Complete ---")
