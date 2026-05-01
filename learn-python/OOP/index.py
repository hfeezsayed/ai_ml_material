#OOP is a programming style where we use objects to represent real-world things.
# Real-world idea:
# A Car has data (color, model) and actions (drive, stop)
# A Student has data (name, roll number) and actions (study, attend class)

# In Python:
# Data → Variables
# Actions → Methods (functions)

#
class Person:
    def __init__(self, name, age): #__init__ this is special method of python
        self.name = name
        self.age = age

p1 = Person("Hafeez", 25)
print(p1.name)
print(p1.age)

#explain above code
#Person - classname
# the function inside of class that is called method.
#self is a parameter and means ye wala object


#2
class Student:
    def __init__(self, name):
        self.name = name
        
    def show_name(self):
        print(self.name)
        
s1 = Student("Hafeez")
s2 = Student("Ali")

s1.show_name()#Hafeez
s2.show_name()#Ali


#3
class Account:
    def __init__(self, balance):
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        
acc1 = Account(1000)    
acc2 = Account(700)

acc1.deposit(500)
acc2.deposit(300)

print(acc1.balance) #1500
print(acc2.balance) #1000


#3
class Counter:
    def __init__(self):
        self.count = 0

    def increase(self):
        self.count += 1

c1 = Counter()
c2 = Counter()

c1.increase()
c1.increase()
c2.increase()

print(c1.count)
print(c2.count)


#4
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello", self.name)

    def introduce(self):
        self.greet()

p = Person("Hafeez")
p.introduce() #Hello Hafeez


