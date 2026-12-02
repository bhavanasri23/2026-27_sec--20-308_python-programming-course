# Task-4: Polymorphism using Method Overriding

class Shape:
    def area(self):
        print("Area of shape")

class Circle(Shape):
    def area(self):
        r = 5
        print("Area of Circle:", 3.14 * r * r)

class Rectangle(Shape):
    def area(self):
        print("Area of Rectangle:", 10 * 5)

# Same method name, different forms - Polymorphism
shapes = [Shape(), Circle(), Rectangle()]

for s in shapes:
    s.area()
