#1 __str__
class Student:
    def __init__(self, name):
        self.name = name
        
    def __str__(self):
        return f"Student name is {self.name}"
        
s = Student("Hafeez")
print(s)


#2 __len__
class Course:
    def __init__(self, students):
        self.students = students
        
    def __len__(self):
        return len(self.students)
        
c = Course(["Ali", "Salman", "Manzar"])
print(len(c))


#3 __add__
class Account:
    def __init__(self, balance):
        self.balance = balance
        
    def __add__(self, other):
        return self.balance + other.balance
        
a1 = Account(1000)
a2 = Account(500)

print(a1 + a2)


#inheritence
class Parent:
    def __init__(self):
        print("Parent init")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child init")

child = Child()
# Output:
# Parent init
# Child init