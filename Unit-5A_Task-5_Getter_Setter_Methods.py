# Task-5: Getter and Setter methods

class Student:
    def __init__(self):
        self.__marks = 0  # private

    # Getter - value teeskovadaniki
    def get_marks(self):
        return self.__marks

    # Setter - value pettadaniki
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")

s1 = Student()
s1.set_marks(95)
print("Marks:", s1.get_marks())

s1.set_marks(150)  # Invalid ani vastundi
