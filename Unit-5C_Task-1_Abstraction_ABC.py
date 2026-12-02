Unit-5C_Task-1_Abstraction_ABC.py#
Task-1: Abstraction using abstract classes (ABC module)

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        r = 5
        print("Area of Circle:", 3.14 * r * r)

class Rectangle(Shape):
    def area(self):
        print("Area of Rectangle:", 10 * 5)

c = Circle()
c.area()

r = Rectangle()
r.area()

# Shape() - direct ga create cheyalem, abstract class kabatti
