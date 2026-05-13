# ===== PYTHON BASICS: VARIABLES AND DATA TYPES =====

# 1. VARIABLES - storing data in memory
name = "Alice"
age = 25
height = 5.7
is_student = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is Student: {is_student}")

# 2. DATA TYPES
# Integer
integer_var = 42
print(f"Integer: {integer_var}, Type: {type(integer_var)}")

# Float
float_var = 3.14
print(f"Float: {float_var}, Type: {type(float_var)}")

# String
string_var = "Hello, Python!"
print(f"String: {string_var}, Type: {type(string_var)}")

# Boolean
bool_var = True
print(f"Boolean: {bool_var}, Type: {type(bool_var)}")

# 3. TYPE CONVERSION
num_str = "100"
num_int = int(num_str)  # Convert string to integer
print(f"Converted: {num_int}, Type: {type(num_int)}")

float_from_int = float(num_int)  # Convert integer to float
print(f"Float: {float_from_int}, Type: {type(float_from_int)}")

str_from_num = str(42)  # Convert number to string
print(f"String: {str_from_num}, Type: {type(str_from_num)}")

# 4. NAMING CONVENTIONS
# Valid variable names
my_variable = 10
MyVariable = 20
_private_var = 30
var123 = 40

# Invalid (would cause error):
# 123var = 50  # Cannot start with number
# my-var = 60  # Cannot use hyphens
# my var = 70  # Cannot have spaces

print("\n--- Variables and Data Types Complete ---")
