# Task-5: Operator Overloading

class Book:
    def __init__(self, pages):
        self.pages = pages

    # + operator ni overload chestunnam
    def __add__(self, other):
        return Book(self.pages + other.pages)

    def display(self):
        print("Total Pages:", self.pages)

b1 = Book(100)
b2 = Book(150)

b3 = b1 + b2  # __add__ call avutundi
b3.display()
