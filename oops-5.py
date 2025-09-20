# Abstraction - Hiding implementation details, showing only essential features

from abc import ABC, abstractmethod

# Abstract base class
class Vehicle(ABC):
    def __init__(self, brand):
        self.brand = brand

    # Abstract method - must be implemented by subclasses
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    # Concrete method - can be used as is
    def honk(self):
        return f"{self.brand} vehicle honks"

# Concrete class implementing abstract methods
class Car(Vehicle):
    def start_engine(self):
        return f"{self.brand} car engine started with key"

    def stop_engine(self):
        return f"{self.brand} car engine stopped"

class Motorcycle(Vehicle):
    def start_engine(self):
        return f"{self.brand} motorcycle engine started with button"

    def stop_engine(self):
        return f"{self.brand} motorcycle engine stopped"

# Interface-like abstract class (only abstract methods)
class Drawable(ABC):
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def get_area(self):
        pass

class Circle(Drawable):
    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        return f"Drawing circle with radius {self.radius}"

    def get_area(self):
        return 3.14 * self.radius ** 2

# Usage
car = Car("Toyota")
bike = Motorcycle("Honda")
circle = Circle(5)

print(car.start_engine())   # Implementation specific to Car
print(bike.start_engine())  # Implementation specific to Motorcycle
print(car.honk())          # Common method from abstract class

print(circle.draw())
print(f"Area: {circle.get_area()}")

# This would cause error - cannot instantiate abstract class
# vehicle = Vehicle("Generic")  # TypeError

# Function using abstraction
def operate_vehicle(vehicle):
    print(vehicle.start_engine())
    print(vehicle.honk())
    print(vehicle.stop_engine())

operate_vehicle(car)   # Works with any Vehicle subclass
operate_vehicle(bike)  # Polymorphic behavior
