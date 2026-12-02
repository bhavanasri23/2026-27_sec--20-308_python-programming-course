# Task-1: Single Inheritance

class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)

# Child class - Person nunchi inherit avutundi
class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def display(self):
        self.show_name()
        print("Roll No:", self.roll)

s1 = Student("Bhavana", 20)
s1.display()
