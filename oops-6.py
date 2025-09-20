# Diamond Problem - Multiple inheritance ambiguity
# We just need to understand this as its asked in interviews, only need explanation
# The Diamond Problem occurs when a class inherits from two classes
# that both inherit from the same base class, creating ambiguity

#     A
#    / \
#   B   C
#    \ /
#     D

# Base class
class A:
    def method(self):
        return "Method from A"

    def common_method(self):
        return "A's common method"

# Two classes inheriting from A
class B(A):
    def method(self):
        return "Method from B"

    def common_method(self):
        return "B's common method"

class C(A):
    def method(self):
        return "Method from C"

    def common_method(self):
        return "C's common method"

# Diamond problem - D inherits from both B and C
class D(B, C):
    pass
#ignore these 10 lines not necessary
# Python's solution: Method Resolution Order (MRO)
d = D()
print(f"D's method: {d.method()}")  # Which method will be called?
print(f"D's common method: {d.common_method()}")

# Check Method Resolution Order
print(f"MRO: {D.__mro__}")
print(f"MRO names: {[cls.__name__ for cls in D.__mro__]}")

# Real-world example
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Mammal(Animal):
    def __init__(self, name, fur_color):
        super().__init__(name)
        self.fur_color = fur_color

    def speak(self):
        return f"{self.name} (mammal) makes a sound"

    def breathe(self):
        return f"{self.name} breathes air"

class Carnivore(Animal):
    def __init__(self, name, diet):
        super().__init__(name)
        self.diet = diet

    def speak(self):
        return f"{self.name} (carnivore) growls"

    def hunt(self):
        return f"{self.name} hunts for food"

# Diamond inheritance
class Dog(Mammal, Carnivore):
    def __init__(self, name, fur_color, diet):
        # Problem: which parent's __init__ to call?
        # Solution: Use super() and cooperative inheritance
        Mammal.__init__(self, name, fur_color)
        self.diet = diet

    def speak(self):
        return f"{self.name} (dog) barks"

# Better solution using super() properly
class BetterAnimal:
    def __init__(self, name, **kwargs):
        self.name = name
        super().__init__(**kwargs)

    def speak(self):
        return f"{self.name} makes a sound"

class BetterMammal(BetterAnimal):
    def __init__(self, fur_color, **kwargs):
        self.fur_color = fur_color
        super().__init__(**kwargs)

    def speak(self):
        return f"{self.name} (mammal) makes a sound"

class BetterCarnivore(BetterAnimal):
    def __init__(self, diet, **kwargs):
        self.diet = diet
        super().__init__(**kwargs)

    def speak(self):
        return f"{self.name} (carnivore) growls"

class BetterDog(BetterMammal, BetterCarnivore):
    def __init__(self, name, fur_color, diet):
        super().__init__(name=name, fur_color=fur_color, diet=diet)

    def speak(self):
        return f"{self.name} (dog) barks"

# Usage and issues
dog = Dog("Rex", "brown", "meat")
print(f"Dog speaks: {dog.speak()}")
print(f"Dog MRO: {[cls.__name__ for cls in Dog.__mro__]}")

better_dog = BetterDog("Max", "golden", "meat")
print(f"Better dog speaks: {better_dog.speak()}")
print(f"Better dog MRO: {[cls.__name__ for cls in BetterDog.__mro__]}")

# Issues with diamond problem:
# 1. Ambiguity in method resolution
# 2. Constructor call problems
# 3. Difficulty in maintaining code
# 4. Unexpected behavior

# Python's solutions:
# 1. Method Resolution Order (MRO) - C3 linearization
# 2. super() function for cooperative inheritance
# 3. Explicit method calls when needed
