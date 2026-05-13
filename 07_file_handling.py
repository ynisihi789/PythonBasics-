# ===== PYTHON BASICS: FILE HANDLING =====

import os

# 1. READING FILES
print("=== READING FILES ===")

# Method 1: read() - read entire file at once
try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print("Using read():")
        print(content)
except FileNotFoundError:
    print("sample.txt not found. Creating a demo file...")
    with open("sample.txt", "w") as file:
        file.write("Line 1: Hello\nLine 2: World\nLine 3: Python\n")
    with open("sample.txt", "r") as file:
        content = file.read()
        print("Using read():")
        print(content)

# Method 2: readline() - read one line at a time
print("\nUsing readline():")
with open("sample.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(f"Line 1: {line1.strip()}")
    print(f"Line 2: {line2.strip()}")

# Method 3: readlines() - read all lines as a list
print("\nUsing readlines():")
with open("sample.txt", "r") as file:
    lines = file.readlines()
    for i, line in enumerate(lines, 1):
        print(f"Line {i}: {line.strip()}")

# Method 4: Iterate through file
print("\nIterating through file:")
with open("sample.txt", "r") as file:
    for line in file:
        print(f"Read: {line.strip()}")

# 2. WRITING FILES
print("\n=== WRITING FILES ===")

# Method 1: write() - overwrite file
with open("output.txt", "w") as file:
    file.write("First line\n")
    file.write("Second line\n")
    file.write("Third line\n")

print("Written to output.txt")

# Method 2: append() - add to file without overwriting
with open("output.txt", "a") as file:
    file.write("Added line\n")

print("Appended to output.txt")

# 3. READING THE WRITTEN FILE
print("\n=== READING WRITTEN FILE ===")
with open("output.txt", "r") as file:
    print(file.read())

# 4. FILE MODES
print("=== FILE MODES ===")
print("'r' - Read (default)")
print("'w' - Write (overwrites)")
print("'a' - Append (add to end)")
print("'r+' - Read and write")
print("'b' - Binary mode (e.g., 'rb', 'wb')")

# 5. CHECKING FILE EXISTENCE
print("\n=== CHECKING FILE EXISTENCE ===")

if os.path.exists("sample.txt"):
    print("sample.txt exists")
else:
    print("sample.txt does not exist")

# 6. FILE INFORMATION
print("\n=== FILE INFORMATION ===")

if os.path.exists("sample.txt"):
    size = os.path.getsize("sample.txt")
    print(f"File size: {size} bytes")
    
    is_file = os.path.isfile("sample.txt")
    print(f"Is file: {is_file}")
    
    is_dir = os.path.isdir("sample.txt")
    print(f"Is directory: {is_dir}")

# 7. WORKING WITH PATHS
print("\n=== WORKING WITH PATHS ===")

# Get absolute path
abs_path = os.path.abspath("sample.txt")
print(f"Absolute path: {abs_path}")

# Get directory and filename
directory = os.path.dirname(abs_path)
filename = os.path.basename(abs_path)
print(f"Directory: {directory}")
print(f"Filename: {filename}")

# Join paths
joined_path = os.path.join("folder", "subfolder", "file.txt")
print(f"Joined path: {joined_path}")

# 8. LISTING FILES
print("\n=== LISTING FILES ===")

current_dir = "."
files = os.listdir(current_dir)
print(f"Files in current directory: {[f for f in files if os.path.isfile(f)]}")

# 9. CREATING AND REMOVING DIRECTORIES
print("\n=== CREATING AND REMOVING DIRECTORIES ===")

# Create directory
dir_name = "test_directory"
if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print(f"Created directory: {dir_name}")

# Create nested directories
nested_dir = os.path.join("test_directory", "sub1", "sub2")
if not os.path.exists(nested_dir):
    os.makedirs(nested_dir)
    print(f"Created nested directory: {nested_dir}")

# Remove directory (must be empty)
if os.path.exists(dir_name):
    try:
        os.rmdir(nested_dir)
        print(f"Removed directory: {nested_dir}")
    except:
        print(f"Could not remove {nested_dir}")

# 10. WORKING WITH JSON FILES
print("\n=== WORKING WITH JSON FILES ===")

import json

# Writing JSON
data = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "coding", "gaming"]
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
print("Written to data.json")

# Reading JSON
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(f"Loaded data: {loaded_data}")

# 11. CLEANING UP TEST FILES
print("\n=== CLEANING UP ===")

files_to_remove = ["sample.txt", "output.txt", "data.json"]
for file in files_to_remove:
    if os.path.exists(file):
        os.remove(file)
        print(f"Removed {file}")

print("\n--- File Handling Complete ---")
