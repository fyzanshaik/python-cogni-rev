# OOP Basics - Classes, Methods, and Keywords

class Car:
    # Class variable
    wheels = 4

    def __init__(self, brand, model):
        # Instance variables meaning what an object will store
        self.brand = brand
        self.model = model

    # Instance method : What an object can use by the . operator
    def start(self):
        return f"{self.brand} {self.model} is starting"

    # Class method : This wont be accessible to outside meaning I cant call this function using . to my object only useful in class or static
    @classmethod
    def get_wheels(cls):
        return cls.wheels

    # Static method : I do not need to create an object to run this function
    @staticmethod
    def is_vehicle():
        return True

    # Special methods (dunder methods) basically if I did comparison between two objects (of same class) these would be used automatically
    # so if I do car1 == car2 the __eq__ logic is used, or when I want to print an object like print(car1) then __str__ will be invoked
    # there;s also __lt__ or __gt__ which is lesser than or greater than comparisons between objects
    def __str__(self):
        return f"{self.brand} {self.model}"

    def __eq__(self, other):
        return self.brand == other.brand

# Usage
car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")

print(car1.start())                    # Instance method
print(Car.get_wheels())                # Class method
print(Car.is_vehicle())                # Static method
print(str(car1))                       # __str__ method
print(car1 == car2)                    # __eq__ method
