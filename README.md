# Cognizant Python Prep

This document contains all the preparation checklist I would need before the interview in terms of Python3

## What to cover?

- A syntax refresher
- Using OOPs and its key concepts
- Sorting algorithms refresher and their implementation
- Basic DSA questions good enough for the interview
- Opening files and closing files and its methods
- List comprehension
- Lambda functions

All collected from previous GenC interview experiences and questions asked by interviewers.

## Basic Python3 Concepts

Python is an **interpreted language** meaning code isn't compiled completely (like in C++ or Java) but it gets executed line by line. To run Python code you just need to install the runtime and execute the code directly. It is a **garbage collected language** meaning it does its own memory management at runtime.

Python **infers** the type of variables by its value meaning it looks at the value, checks what type it is and assigns it an appropriate type. It is a **dynamically typed language** meaning a variable can be any type without any restrictions and can be changed to different types (except when it's constant).

**None type** in Python basically indicates a variable has "No" or "Empty" value.

## Syntax Refresher

### Variable Declaration

```python
# Simple declaration
name = "batman"  # inferred type string
age = 40  # inferred type integer
money = 99999999999.9  # inferred type float

# Multiple assignment in one line
name, age, money = "batman", 40, 999999999999.9
```

### String Operations

```python
name = "Batman"
title = "Hero"

# Formatted string (f-string syntax for dynamic strings)
full_text = f"My name is {name} and I am a {title}"  # My name is Batman and I am a Hero

text = " Hello World "
text.strip()  # "Hello World"
text.lower()  # " hello world "
text.upper()  # " HELLO WORLD "
text.replace("World", "Python")  # " Hello Python "
text.split()  # ["Hello", "World"] - splits by space by default
"Hello" in text  # True
len(text)  # 15
```

### Lists/Arrays in Python3

```python
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Access
first = fruits[0]  # "apple"
last = fruits[-1]  # "orange"

# Slicing
subset = numbers[1:4]  # [2, 3, 4]
reverse = numbers[::-1]  # [5, 4, 3, 2, 1]

# Methods
fruits.append("grape")  # Add to end
fruits.insert(1, "kiwi")  # Insert at index
fruits.remove("banana")  # Remove first occurrence
popped = fruits.pop()  # Remove and return last
fruits.extend(["mango", "pear"])  # Add multiple items
fruits.sort()  # Sort in place
fruits.reverse()  # Reverse in place
```

### List Comprehensions

**Important for interviews - practice typing these out!**

List comprehensions are a concise and elegant way to create lists in Python by applying an expression to each item in an existing iterable (like a list, tuple, or range).

```python
# Basic syntax
new_list = [expression for item in iterable]

# Examples
squares = [x**2 for x in range(10)]  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
evens = [x for x in range(20) if x % 2 == 0]  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```

### Tuples

Tuples are **ordered but immutable** data structures.

```python
point = (3, 4)
colors = ("red", "green", "blue")
single_item = (42,)  # Note the comma for single item

# Unpacking
x, y = point
first, *rest, last = colors  # first="red", rest=["green"], last="blue"
```

**Note:** YOU CANNOT CHANGE VALUES OF TUPLES after creation.

### Dictionaries (Maps)

A data structure that stores data in "key": value pairs where keys are typically strings. Dictionaries help us quickly look up data in O(1) time.

```python
test_dict = {}  # empty dict
person = {"name": "Batman", "age": 40, "city": "Gotham"}

# Accessing values
print(person["name"])  # Batman

# What if a key doesn't exist?
# print(person["wife"])  # KeyError - BAD!
```

#### Safe ways to handle missing keys:

**1. Using .get() method:**

```python
person_wife = person.get("wife")  # Returns None if key doesn't exist
if person_wife is None:
    print("He is a loser")
```

**2. Using "in" operator:**

```python
if "wife" in person:
    print(person["wife"])
```

**3. Try-except:**

```python
try:
    person_wife = person["wife"]
except KeyError:
    print("He is a loser")
```

#### Dictionary methods:

```python
person.keys()    # Returns all keys: dict_keys(['name', 'age', 'city'])
person.values()  # Returns all values: dict_values(['Batman', 40, 'Gotham'])
person.items()   # Returns key-value pairs: dict_items([('name', 'Batman'), ('age', 40), ('city', 'Gotham')])

# Adding/updating
person["job"] = "Vigilante"  # Adds new key or updates existing
```

**Note:** Dictionaries don't allow duplicate keys. If a key exists, its value gets overwritten.

### Sets (Mutable, Unique elements)

Sets store only **UNIQUE** elements and maintain no particular order (not always sorted as mentioned in original).

```python
# Creation
numbers = {1, 2, 3, 4, 5}
unique_letters = set("hello")  # {'h', 'e', 'l', 'o'}

# Operations
numbers.add(6)
numbers.remove(1)     # KeyError if not found
numbers.discard(10)   # No error if not found

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union = set1 | set2           # {1, 2, 3, 4, 5}
intersection = set1 & set2    # {3}
difference = set1 - set2      # {1, 2}
```

## Control Flow

### Conditional Statements

```python
# if-elif-else
age = 18
if age < 13:
    category = "child"
elif age < 20:
    category = "teenager"
else:
    category = "adult"

# Ternary operator
status = "adult" if age >= 18 else "minor"

# Truthiness
# Falsy values: False, None, 0, "", [], {}, set()
# Everything else is truthy
if not my_list:  # Check if list is empty
    print("List is empty")
```

### Loops

#### For Loops

```python
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8
    print(i)
```

**Note:** `range(start, stop, step)` where start is inclusive, stop is exclusive.

- `range(5)` = `range(0, 5)` = 0, 1, 2, 3, 4
- `range(0, 10, 2)` = 0, 2, 4, 6, 8 (step of 2)

#### Reverse iteration:

```python
# To iterate backwards through an array
for i in range(len(array)-1, -1, -1):
    print(array[i])
```

#### Iterate over collections:

```python
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)
```

#### Enumerate (index and value):

```python
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Practical examples
numbers = [10, 20, 30, 40, 50]
for index, value in enumerate(numbers):
    if value > 25:
        print(f"Value {value} found at index {index}")

# Modifying list elements
scores = [85, 92, 78, 96, 88]
for index, score in enumerate(scores):
    scores[index] = score + 5
print(scores)  # [90, 97, 83, 101, 93]
```

#### While Loops

```python
count = 0
while count < 5:
    print(count)
    count += 1

# Loop control
for i in range(10):
    if i == 3:
        continue  # Skip this iteration
    if i == 7:
        break     # Exit loop
    print(i)
```

## Functions

### Basic Functions

```python
def sum_numbers(a, b):
    return a + b

# Default parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# Variable arguments
def sum_all(*args):
    return sum(args)
# Usage: sum_all(1, 2, 3, 4, 5, 6) - converts to list and sums all
```

### Lambda Functions (Higher-order functions)

Lambda functions help us write straightforward functions in one line:

```python
sum_lambda = lambda a, b: a + b
square = lambda x: x**2
```

## Built-in Functions

### Type Conversion

```python
int("123")       # 123
float("3.14")    # 3.14
str(42)          # "42"
bool(1)          # True
list("hello")    # ['h', 'e', 'l', 'l', 'o']
```

### Math Functions

```python
abs(-5)          # 5
min(1, 2, 3)     # 1
max(1, 2, 3)     # 3
sum([1, 2, 3])   # 6
round(3.14159, 2) # 3.14
pow(2, 3)        # 8
```

### Sequence Functions

```python
len([1, 2, 3])    # 3
sorted([3, 1, 2]) # [1, 2, 3] - returns new sorted list
reversed([1, 2, 3]) # [3, 2, 1] - returns iterator
```

### Important Difference: sort() vs sorted()

```python
numbers = [5, 2, 5, 7, 23, 8]

# sort() - modifies original list in-place, returns None
numbers.sort()
print(numbers)  # [2, 5, 5, 7, 8, 23]

# sorted() - returns new sorted list, original unchanged
numbers = [5, 2, 5, 7, 23, 8]
new_numbers = sorted(numbers)
print(new_numbers)  # [2, 5, 5, 7, 8, 23]
print(numbers)      # [5, 2, 5, 7, 23, 8] - unchanged
```

## File Operations

### Opening and Closing Files

```python
# Basic file operations
with open("filename.txt", "r") as file:
    content = file.read()
    # File automatically closes when exiting the 'with' block

# Different modes
with open("file.txt", "w") as file:  # Write mode
    file.write("Hello World")

with open("file.txt", "a") as file:  # Append mode
    file.write("New line")

# Reading line by line
with open("file.txt", "r") as file:
    for line in file:
        print(line.strip())
```

## Object-Oriented Programming (OOPs)

### Basic Class Structure

```python
class Person:
    # Class variable (shared by all instances)
    species = "Homo sapiens"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old"

    def __str__(self):
        return f"Person(name='{self.name}', age={self.age})"

# Usage
person = Person("Alice", 25)
print(person.introduce())
```

### Inheritance

```python
class Employee(Person):
    def __init__(self, name, age, job_title):
        super().__init__(name, age)  # Call parent constructor
        self.job_title = job_title

    def introduce(self):  # Override parent method
        return f"Hi, I'm {self.name}, I work as a {self.job_title}"
```

## Exception Handling

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("No errors occurred")
finally:
    print("This always executes")
```

## The `if __name__ == "__main__":` Pattern

The `if __name__ == "__main__":` construct is a Python idiom that allows you to control when certain code runs.

```python
def main_logic():
    print("This is the main program logic")

if __name__ == "__main__":
    # This code only runs when the script is executed directly
    # NOT when it's imported as a module
    main_logic()
```

**Why use this pattern?**

- When you create a Python file and write logic without putting it inside a function, Python executes it immediately
- This pattern allows your code to be both importable as a module AND executable as a script
- It's considered a Python best practice for any reusable code

# LIST VS TUPLES (interview)

## Key Differences

| Aspect          | Lists                | Tuples                    |
| --------------- | -------------------- | ------------------------- |
| **Mutability**  | Mutable (can change) | Immutable (cannot change) |
| **Syntax**      | `[1, 2, 3]`          | `(1, 2, 3)`               |
| **Performance** | Slower               | Faster                    |
| **Memory**      | More memory          | Less memory               |
| **Use Case**    | Dynamic data         | Fixed data                |

## Code Examples

### 1. Mutability

```python
# Lists - can be modified
my_list = [1, 2, 3]
my_list[0] = 10        # ✅ Works
my_list.append(4)      # ✅ Works
print(my_list)         # [10, 2, 3, 4]

# Tuples - cannot be modified
my_tuple = (1, 2, 3)
# my_tuple[0] = 10     # ❌ TypeError
# my_tuple.append(4)   # ❌ AttributeError
```

### 2. Creation

```python
# Lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
empty_list = []

# Tuples
coordinates = (10, 20)
colors = ("red", "green", "blue")
single_item = (42,)    # Note the comma!
empty_tuple = ()
```

### 3. Available Methods

```python
# List methods (many)
my_list = [1, 2, 3]
my_list.append(4)      # Add item
my_list.remove(2)      # Remove item
my_list.insert(1, 5)   # Insert at position
my_list.sort()         # Sort in place
my_list.reverse()      # Reverse in place

# Tuple methods (only 2)
my_tuple = (1, 2, 3, 2)
count = my_tuple.count(2)    # Count occurrences
index = my_tuple.index(3)    # Find index
```

### 4. Performance Comparison

```python
import sys

# Memory usage
list_data = [1, 2, 3, 4, 5]
tuple_data = (1, 2, 3, 4, 5)

print(f"List size: {sys.getsizeof(list_data)} bytes")
print(f"Tuple size: {sys.getsizeof(tuple_data)} bytes")
# Tuples use less memory

# Access speed - tuples are faster for iteration
```

## When to Use Each

### Use **Lists** when:

- Data needs to change (add/remove/modify elements)
- Building dynamic collections
- Need list methods (append, remove, sort, etc.)
- Working with data that grows or shrinks

```python
# Examples where lists are better
shopping_cart = ["milk", "bread"]
shopping_cart.append("eggs")        # Adding items
shopping_cart.remove("milk")        # Removing items

scores = [85, 92, 78]
scores.sort()                       # Sorting data
```

### Use **Tuples** when:

- Data should not change (coordinates, database records)
- Better performance needed
- Used as dictionary keys
- Returning multiple values from functions

```python
# Examples where tuples are better
point = (10, 20)                    # Coordinates shouldn't change
rgb_color = (255, 0, 128)           # Color values are fixed

# Returning multiple values
def get_name_age():
    return "Alice", 25              # Returns a tuple

name, age = get_name_age()          # Tuple unpacking

# Dictionary keys (tuples work, lists don't)
locations = {(0, 0): "origin", (1, 1): "point"}
```

## Common Gotchas

### 1. Single Item Tuple

```python
# Wrong way
not_a_tuple = (42)     # This is just an integer
print(type(not_a_tuple))  # <class 'int'>

# Correct way
is_a_tuple = (42,)     # Note the comma
print(type(is_a_tuple))   # <class 'tuple'>
```

### 2. Tuple Unpacking

```python
# Works with both
coordinates = (10, 20)
x, y = coordinates      # Unpacking

data = [1, 2, 3]
a, b, c = data         # Also works with lists
```

## Quick Summary

**Lists**: Use when you need a **shopping cart** - add, remove, change items
**Tuples**: Use when you need **coordinates** - fixed values that don't change

Both are ordered and allow duplicates, but the mutability difference is the key factor in choosing between them!
