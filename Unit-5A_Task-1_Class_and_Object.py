# Task-1: Create a class and object, access attributes/methods

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)

# Creating object
s1 = Student("Bhavana", 20)
s1.display()
