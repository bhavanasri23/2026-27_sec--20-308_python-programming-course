# Task-2: Multiple and Multilevel Inheritance

# --- MULTIPLE INHERITANCE ---
# Okka child ki 2 parents
class Father:
    def father_skill(self):
        print("Father: Driving")

class Mother:
    def mother_skill(self):
        print("Mother: Cooking")

class Child(Father, Mother):
    def child_skill(self):
        print("Child: Coding")

print("--- Multiple Inheritance ---")
c = Child()
c.father_skill()
c.mother_skill()
c.child_skill()

# --- MULTILEVEL INHERITANCE ---
# Grandparent -> Parent -> Child la chain
class Grandparent:
    def show_grandparent(self):
        print("Grandparent: Property")

class Parent(Grandparent):
    def show_parent(self):
        print("Parent: Business")

class Son(Parent):
    def show_son(self):
        print("Son: Student")

print("\n--- Multilevel Inheritance ---")
s = Son()
s.show_grandparent()
s.show_parent()
s.show_son()
