# ===== PYTHON BASICS: CONTROL FLOW =====

# 1. IF STATEMENTS
print("=== IF STATEMENTS ===")
age = 20

if age >= 18:
    print("You are an adult")

# 2. IF-ELSE STATEMENTS
print("\n=== IF-ELSE STATEMENTS ===")
score = 45

if score >= 50:
    print("You passed")
else:
    print("You failed")

# 3. IF-ELIF-ELSE STATEMENTS
print("\n=== IF-ELIF-ELSE STATEMENTS ===")
grade_score = 85

if grade_score >= 90:
    grade = "A"
elif grade_score >= 80:
    grade = "B"
elif grade_score >= 70:
    grade = "C"
elif grade_score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {grade_score}, Grade: {grade}")

# 4. NESTED IF STATEMENTS
print("\n=== NESTED IF STATEMENTS ===")
user_age = 25
has_license = True

if user_age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("Get a license to drive")
else:
    print("You are too young to drive")

# 5. FOR LOOPS - Iterating over sequences
print("\n=== FOR LOOPS ===")

# Loop through a list
print("Numbers 1-5:")
for num in [1, 2, 3, 4, 5]:
    print(num, end=" ")
print()

# Loop with range()
print("\nUsing range (0-4):")
for i in range(5):
    print(i, end=" ")
print()

# Loop through string
print("\nCharacters in 'Python':")
for char in "Python":
    print(char, end=" ")
print()

# Loop with range(start, stop, step)
print("\nNumbers 0-10 (step by 2):")
for num in range(0, 11, 2):
    print(num, end=" ")
print()

# 6. FOR LOOP WITH ENUMERATE
print("\n=== FOR LOOP WITH ENUMERATE ===")
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 7. WHILE LOOPS
print("\n=== WHILE LOOPS ===")
count = 1
while count <= 5:
    print(count, end=" ")
    count += 1
print()

# 8. WHILE LOOP WITH BREAK
print("\n=== WHILE WITH BREAK ===")
user_input = ""
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    print(f"You entered: {user_input}")

# 9. WHILE LOOP WITH CONTINUE
print("\n=== WHILE WITH CONTINUE ===")
num = 0
while num < 5:
    num += 1
    if num == 3:
        continue  # Skip this iteration
    print(num, end=" ")
print()

# 10. FOR LOOP WITH BREAK
print("\n=== FOR LOOP WITH BREAK ===")
for num in range(1, 6):
    if num == 3:
        break  # Exit the loop
    print(num, end=" ")
print()

# 11. FOR LOOP WITH CONTINUE
print("\n=== FOR LOOP WITH CONTINUE ===")
for num in range(1, 6):
    if num == 3:
        continue  # Skip this iteration
    print(num, end=" ")
print()

# 12. FOR-ELSE AND WHILE-ELSE
print("\n=== FOR-ELSE (executes if loop completes normally) ===")
for num in range(1, 4):
    print(num)
else:
    print("Loop completed successfully")

print("\n=== FOR-ELSE WITH BREAK ===")
for num in range(1, 10):
    if num == 5:
        break
    print(num)
else:
    print("This won't print because we broke out of the loop")

print("\n--- Control Flow Complete ---")
