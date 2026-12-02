# Task-4: Encapsulation using private and protected attributes

class Student:
    def __init__(self, name, roll, marks):
        self.name = name              # public
        self._roll = roll             # protected - _ tho
        self.__marks = marks          # private - __ tho

    def display(self):
        print("Name:", self.name)
        print("Roll (protected):", self._roll)
        print("Marks (private):", self.__marks)

s1 = Student("Bhavana", 20, 95)
s1.display()

# Access from outside
print("Public:", s1.name)
print("Protected:", s1._roll)
# print(s1.__marks) - Error vastundi, direct access kudadu
print("Private via name mangling:", s1._Student__marks)
