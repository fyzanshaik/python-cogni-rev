# Object-Oriented Programming (OOP) Complete Guide

## Table of Contents

1. [What is OOP?](#what-is-oop)
2. [Core OOP Concepts](#core-oop-concepts)
3. [Class Components](#class-components)
4. [Access Modifiers](#access-modifiers)
5. [Advanced Concepts](#advanced-concepts)

---

## What is OOP?

**Object-Oriented Programming (OOP)** is a programming paradigm that organizes code into objects and classes, modeling real-world entities and their interactions.

### Key Benefits:

-  **Modularity**: Code is organized into discrete objects
-  **Reusability**: Classes can be reused and extended
-  **Maintainability**: Easier to modify and debug
-  **Scalability**: Better for large applications

---

## Core OOP Concepts

### 1. **Encapsulation** 🔒

**Definition**: Bundling data and methods together while controlling access to them.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance      # Protected
        self.__pin = 1234           # Private

    def deposit(self, amount):      # Public method
        if amount > 0:
            self._balance += amount

    def __validate_pin(self, pin):  # Private method
        return pin == self.__pin
```

```mermaid
graph TD
    A[BankAccount Class] --> B[Public Methods]
    A --> C[Protected Data]
    A --> D[Private Data]
    B --> E["deposit()"]
    B --> F["withdraw()"]
    C --> G["_balance"]
    D --> H["__pin"]
    D --> I["__validate_pin()"]
```

### 2. **Inheritance** 🧬

**Definition**: Creating new classes based on existing classes, inheriting their properties and methods.

```python
class Animal:                    # Parent class
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):               # Child class
    def speak(self):             # Override parent method
        return f"{self.name} barks"

    def fetch(self):             # New method
        return f"{self.name} fetches ball"
```

```mermaid
graph TD
    A[Animal] --> B[Dog]
    A --> C[Cat]
    A --> D[Bird]
    A1[name] --> A
    A2["speak()"] --> A
    B1[breed] --> B
    B2["fetch()"] --> B
    C1["climb()"] --> C
    D1["fly()"] --> D
```

### 3. **Polymorphism** 🎭

**Definition**: Same interface, different implementations. Objects of different types can be treated uniformly.

```python
def animal_sound(animal):        # Same function works for all
    return animal.speak()

dog = Dog("Buddy")
cat = Cat("Whiskers")

print(animal_sound(dog))         # "Buddy barks"
print(animal_sound(cat))         # "Whiskers meows"
```

```mermaid
graph LR
    A["animal_sound()"] --> B["Dog.speak()"]
    A --> C["Cat.speak()"]
    A --> D["Bird.speak()"]
    B --> E["Buddy barks"]
    C --> F["Whiskers meows"]
    D --> G["Tweety chirps"]
```

### 4. **Abstraction** 🎨

**Definition**: Hiding implementation details and showing only essential features.

```python
from abc import ABC, abstractmethod

class Shape(ABC):                # Abstract class
    @abstractmethod
    def area(self):              # Must be implemented
        pass

    def display(self):           # Concrete method
        return f"Area: {self.area()}"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):              # Implementation required
        return 3.14 * self.radius ** 2
```

```mermaid
graph TD
    A[Shape - Abstract] --> B[Circle]
    A --> C[Rectangle]
    A --> D[Triangle]
    A1["area() - Abstract"] --> A
    A2["display() - Concrete"] --> A
    B1["area() Implementation"] --> B
    C1["area() Implementation"] --> C
    D1["area() Implementation"] --> D
```

---

## Class Components

### Basic Class Structure

```python
class ClassName:
    class_variable = "shared"    # Class variable

    def __init__(self, param):   # Constructor
        self.instance_var = param # Instance variable

    def instance_method(self):   # Instance method
        return self.instance_var

    @classmethod
    def class_method(cls):       # Class method
        return cls.class_variable

    @staticmethod
    def static_method():         # Static method
        return "No self or cls needed"
```

### Method Types Comparison

| Method Type  | Decorator       | First Parameter | Access To             | Use Case                   |
| ------------ | --------------- | --------------- | --------------------- | -------------------------- |
| **Instance** | None            | `self`          | Instance & Class data | Object-specific operations |
| **Class**    | `@classmethod`  | `cls`           | Class data only       | Alternative constructors   |
| **Static**   | `@staticmethod` | None            | Nothing               | Utility functions          |

### Special Methods (Dunder Methods)

| Method       | Purpose                  | Example               |
| ------------ | ------------------------ | --------------------- |
| `__init__()` | Constructor              | Object initialization |
| `__str__()`  | String representation    | `print(obj)`          |
| `__repr__()` | Developer representation | `repr(obj)`           |
| `__eq__()`   | Equality comparison      | `obj1 == obj2`        |
| `__lt__()`   | Less than comparison     | `obj1 < obj2`         |
| `__add__()`  | Addition operator        | `obj1 + obj2`         |
| `__len__()`  | Length                   | `len(obj)`            |

---

## Access Modifiers

### Python Access Control

| Modifier      | Syntax   | Access Level       | Inheritance | Example         |
| ------------- | -------- | ------------------ | ----------- | --------------- |
| **Public**    | `name`   | Everywhere         | ✅ Yes      | `self.name`     |
| **Protected** | `_name`  | Class + Subclasses | ✅ Yes      | `self._balance` |
| **Private**   | `__name` | Same class only    | ❌ No       | `self.__pin`    |

### Visual Representation

```mermaid
graph TD
    A[Class MyClass] --> B[Public: accessible everywhere]
    A --> C[Protected: _method - accessible in class/subclass]
    A --> D[Private: __method - accessible in same class only]

    E[Outside Code] --> B
    E -.-> C
    E -.-> |"❌ No Access"| D

    F[Subclass] --> B
    F --> C
    F -.-> |"❌ No Access"| D
```

### Code Example

```python
class Parent:
    def __init__(self):
        self.public = "Everyone can see"
        self._protected = "Subclasses can see"
        self.__private = "Only Parent can see"

    def _protected_method(self):
        return "Protected method"

    def __private_method(self):
        return "Private method"

class Child(Parent):
    def test_access(self):
        print(self.public)           # ✅ Works
        print(self._protected)       # ✅ Works
        print(self._protected_method()) # ✅ Works
        # print(self.__private)      # ❌ AttributeError
        # print(self.__private_method()) # ❌ AttributeError
```

---

## Advanced Concepts

### Multiple Inheritance & Diamond Problem

```mermaid
graph TD
    A[Animal] --> B[Mammal]
    A --> C[Carnivore]
    B --> D[Dog]
    C --> D

    E["Diamond Problem:<br/>Which method to use?"] --> D
```

**Method Resolution Order (MRO)** solves this:

```python
class Dog(Mammal, Carnivore):  # Left to right priority
    pass

print(Dog.__mro__)  # Shows resolution order
```

### Composition vs Inheritance

| Aspect           | Inheritance       | Composition        |
| ---------------- | ----------------- | ------------------ |
| **Relationship** | "IS-A"            | "HAS-A"            |
| **Coupling**     | Tight             | Loose              |
| **Flexibility**  | Less flexible     | More flexible      |
| **Example**      | `Dog IS-A Animal` | `Car HAS-A Engine` |

```python
# Inheritance: IS-A relationship
class Dog(Animal):
    pass

# Composition: HAS-A relationship
class Car:
    def __init__(self):
        self.engine = Engine()  # Car HAS-A Engine
        self.wheels = [Wheel() for _ in range(4)]
```

### Design Patterns Summary

| Pattern       | Purpose            | OOP Concept Used        |
| ------------- | ------------------ | ----------------------- |
| **Factory**   | Object creation    | Abstraction             |
| **Observer**  | Event notification | Polymorphism            |
| **Decorator** | Add functionality  | Inheritance/Composition |
| **Singleton** | Single instance    | Encapsulation           |

---

## Quick Reference Cheat Sheet

### When to Use Each Concept

-  **Encapsulation**: Always! Bundle related data and methods
-  **Inheritance**: When you have "IS-A" relationships
-  **Polymorphism**: When different objects need same interface
-  **Abstraction**: When you want to define contracts/interfaces

### Common Interview Questions

1. **"Explain the four pillars of OOP"** ➜ Encapsulation, Inheritance, Polymorphism, Abstraction
2. **"Difference between `_` and `__`"** ➜ Protected vs Private access
3. **"What is Method Resolution Order?"** ➜ Python's way to resolve diamond problem
4. **"Composition vs Inheritance?"** ➜ HAS-A vs IS-A relationships

### Best Practices

✅ **Do:**

-  Use meaningful class and method names
-  Keep classes focused on single responsibility
-  Prefer composition over inheritance when possible
-  Use abstract base classes for contracts

❌ **Don't:**

-  Access private members from outside class
-  Create deep inheritance hierarchies
-  Put unrelated functionality in same class
-  Ignore the principle of least privilege
