# Task-3: Instance, Class and Static Methods

class Student:
    college = "NRI IT"  # class variable

    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    # Instance Method - object tho call chestam
    def display(self):
        print("Name:", self.name, "Roll:", self.roll)

    # Class Method - class tho call chestam
    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    # Static Method - normal function laga
    @staticmethod
    def greet():
        print("Welcome to Python OOP!")

# Objects
s1 = Student("Bhavana", 20)
s1.display()
Student.show_college()
Student.greet()
