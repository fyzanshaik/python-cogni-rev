# Inheritance - Child class inherits from parent class

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

    def sleep(self):
        return f"{self.name} is sleeping"

# Child class inheriting from Animal
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent constructor : Only though super keyword we can invoke the parent cosnstructor
        self.breed = breed # so through parent construc we set the name but as each dog has different breed we set it manually here

    def speak(self):  # Override parent method
        return f"{self.name} barks"

    def fetch(self):  # New method specific to Dog
        return f"{self.name} is fetching the ball"

# Another child class
class Cat(Animal):
    def speak(self):  # Override parent method
        return f"{self.name} meows"

    def climb(self):  # New method specific to Cat
        return f"{self.name} is climbing a tree"

# Multiple Inheritance - inheriting from multiple parents
class Robot:
    def __init__(self, model):
        self.model = model

    def compute(self):
        return f"{self.model} is computing"

class RobotDog(Dog, Robot):  # Inherits from both Dog and Robot
    def __init__(self, name, breed, model):
        Dog.__init__(self, name, breed)
        Robot.__init__(self, model)

    def patrol(self):
        return f"{self.name} robot dog is patrolling"

# Usage
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers")
robot_dog = RobotDog("Rex", "Mechanical", "RD-100")

print(dog.speak())        # Override method
print(dog.sleep())        # Inherited method
print(dog.fetch())        # New method

print(cat.speak())        # Override method
print(cat.climb())        # New method

print(robot_dog.speak())  # From Dog
print(robot_dog.compute()) # From Robot
print(robot_dog.patrol()) # New method

# Check inheritance
print(isinstance(dog, Animal))  # True
print(isinstance(dog, Dog))     # True
