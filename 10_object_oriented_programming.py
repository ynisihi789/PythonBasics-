# ===== PYTHON BASICS: OBJECT-ORIENTED PROGRAMMING =====

# 1. CLASSES AND OBJECTS
print("=== CLASSES AND OBJECTS ===")

class Dog:
    # Class variable
    species = "Canis familiaris"
    
    # Constructor
    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age
    
    # Instance method
    def describe(self):
        return f"{self.name} is {self.age} years old"
    
    def speak(self):
        return f"{self.name} says Woof!"

# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.describe())
print(dog2.describe())
print(dog1.speak())
print(f"Dog species: {Dog.species}")

# 2. INSTANCE VARIABLES VS CLASS VARIABLES
print("\n=== INSTANCE VS CLASS VARIABLES ===")

class Car:
    wheels = 4  # Class variable (shared)
    
    def __init__(self, make, model):
        self.make = make  # Instance variable
        self.model = model  # Instance variable

car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")

print(f"car1: {car1.make} {car1.model}, wheels: {car1.wheels}")
print(f"car2: {car2.make} {car2.model}, wheels: {car2.wheels}")

# 3. METHODS
print("\n=== METHODS ===")

class Calculator:
    def __init__(self, initial_value=0):
        self.value = initial_value
    
    # Instance method
    def add(self, x):
        self.value += x
        return self.value
    
    def subtract(self, x):
        self.value -= x
        return self.value
    
    def multiply(self, x):
        self.value *= x
        return self.value
    
    def get_value(self):
        return self.value
    
    # Class method
    @classmethod
    def from_string(cls, value_str):
        return cls(int(value_str))
    
    # Static method
    @staticmethod
    def is_even(n):
        return n % 2 == 0

calc = Calculator(10)
print(f"Initial: {calc.value}")
print(f"After adding 5: {calc.add(5)}")
print(f"After subtracting 3: {calc.subtract(3)}")
print(f"After multiplying by 2: {calc.multiply(2)}")

# Class method
calc2 = Calculator.from_string("100")
print(f"From string: {calc2.get_value()}")

# Static method
print(f"Is 4 even? {Calculator.is_even(4)}")
print(f"Is 7 even? {Calculator.is_even(7)}")

# 4. INHERITANCE
print("\n=== INHERITANCE ===")

class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Cat(Animal):
    def speak(self):  # Override parent method
        return f"{self.name} says Meow!"

class Bird(Animal):
    def speak(self):
        return f"{self.name} chirps"

# Polymorphism - same method, different behavior
animals = [Cat("Whiskers"), Bird("Tweety"), Animal("Generic")]

for animal in animals:
    print(animal.speak())

# 5. SUPER() FUNCTION
print("\n=== SUPER() FUNCTION ===")

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def info(self):
        return f"Brand: {self.brand}"

class Motorcycle(Vehicle):
    def __init__(self, brand, cc):
        super().__init__(brand)
        self.cc = cc
    
    def info(self):
        return f"{super().info()}, {self.cc}cc"

bike = Motorcycle("Harley-Davidson", 1200)
print(bike.info())

# 6. MULTIPLE INHERITANCE
print("\n=== MULTIPLE INHERITANCE ===")

class Flyable:
    def fly(self):
        return "Flying"

class Swimmable:
    def swim(self):
        return "Swimming"

class Duck(Flyable, Swimmable):
    def quack(self):
        return "Quack!"

duck = Duck()
print(duck.fly())
print(duck.swim())
print(duck.quack())

# 7. PROPERTY DECORATORS
print("\n=== PROPERTY DECORATORS ===")

class Person:
    def __init__(self, first_name, last_name):
        self._first_name = first_name
        self._last_name = last_name
    
    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"
    
    @full_name.setter
    def full_name(self, name):
        self._first_name, self._last_name = name.split()
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

person = Person("John", "Doe")
print(f"Full name: {person.full_name}")

person.full_name = "Jane Smith"
print(f"Updated: {person.full_name}")

# 8. SPECIAL METHODS (DUNDER METHODS)
print("\n=== SPECIAL METHODS ===")

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __len__(self):
        return self.pages
    
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        return self.pages < other.pages

book1 = Book("Python 101", "Alice", 300)
book2 = Book("Python 101", "Alice", 300)
book3 = Book("Advanced Python", "Bob", 500)

print(str(book1))
print(repr(book1))
print(f"Length: {len(book1)}")
print(f"book1 == book2: {book1 == book2}")
print(f"book1 < book3: {book1 < book3}")

# 9. ENCAPSULATION
print("\n=== ENCAPSULATION ===")

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private variable
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        return self.__balance
    
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        return self.__balance
    
    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
print(f"Deposit 500: {account.deposit(500)}")
print(f"Withdraw 200: {account.withdraw(200)}")
print(f"Balance: {account.get_balance()}")

# Cannot access private variable directly
# print(account.__balance)  # This would cause an error

# 10. ABSTRACT CLASSES
print("\n=== ABSTRACT CLASSES ===")

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

rect = Rectangle(4, 5)
circle = Circle(3)

print(f"Rectangle area: {rect.area()}")
print(f"Rectangle perimeter: {rect.perimeter()}")
print(f"Circle area: {circle.area():.2f}")
print(f"Circle perimeter: {circle.perimeter():.2f}")

print("\n--- Object-Oriented Programming Complete ---")
