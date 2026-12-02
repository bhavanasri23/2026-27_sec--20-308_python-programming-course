# Task-2: Demonstrate constructor (__init__) in a class

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        print("Constructor called - Object created!")

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)

# Creating objects - constructor automatically calls
s1 = Student("Bhavana", 20)
s1.display()

s2 = Student("Siri", 21)
s2.display()
