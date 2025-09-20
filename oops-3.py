# Polymorphism - Same method name, different behavior

class Shape:
    #Here we define this function like we say Shape should definitely have an area function (as shapes do have an area), but their implementation
    # of each area is different for each child class so we leave this blank leaving it for the child class to implement their own logic
    def area(self):
        pass

    def draw(self):
        return "Drawing a shape"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):  # Different implementation
        return 3.14 * self.radius ** 2

    def draw(self):  # Different implementation
        return "Drawing a circle"

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):  # Different implementation
        return self.width * self.height

    def draw(self):  # Different implementation
        return "Drawing a rectangle"

# Function that works with any shape (polymorphism)
def print_shape_info(shape):
    print(f"Area: {shape.area()}")
    print(f"Drawing: {shape.draw()}")

# Method Overloading using default parameters
class Calculator:
    def add(self, a, b=0, c=0):
        return a + b + c

# Operator Overloading
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):  # Overload + operator
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Point({self.x}, {self.y})"

# Usage
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]

# Polymorphic behavior - same method call, different results
for shape in shapes:
    print_shape_info(shape)
    print("-" * 20)

# Method overloading
calc = Calculator()
print(calc.add(1))        # 1
print(calc.add(1, 2))     # 3
print(calc.add(1, 2, 3))  # 6

# Operator overloading
p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2  # Uses __add__ method
print(p3)     # Point(4, 6)
