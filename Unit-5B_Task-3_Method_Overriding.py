# Task-3: Method Overriding using Inheritance

class Animal:
    def sound(self):
        print("Animal makes a sound")

# Child class - same method name, different output
class Dog(Animal):
    def sound(self):  # overriding
        print("Dog barks: Bow Bow!")

class Cat(Animal):
    def sound(self):  # overriding
        print("Cat meows: Meow Meow!")

a = Animal()
a.sound()

d = Dog()
d.sound()

c = Cat()
c.sound()
