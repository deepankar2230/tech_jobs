#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Task 1: Vehicle Hierarchy
# •	Create a base class Vehicle with attributes like speed, color, and a method start().
# •	Create subclasses: Car, Bike, and Truck that inherit from Vehicle.
# •	Add specific methods like loadCargo() in Truck, playMusic() in Car.


# In[3]:


class vehicle:
    def __init__(self,speed,color):
        self.speed=speed
        self.color=color
    def start(self):
        print(f"The {self.color} vehicle starts moving at {self.speed} km/h.")
class car(vehicle):
    def playmusic(self):
        print("play music in the car")
        
class bike(vehicle):
    def ringbell(self):
        print("ringing the bike bell")
class truck(vehicle):
    def loadCargo(self):
        print("Loading cargo into the truck")
my_car=car(120,"black")
my_car.start()
my_car.playmusic()
my_bike=bike(60,"red")
my_bike.start()
my_bike.ringbell()
my_truck=truck(80,"blue")
my_truck.start()
my_truck.loadCargo()


# In[4]:


# Task 2: Employee Management System
# •	Base class: Employee with name, salary, and work().
# •	Subclasses: Manager, Developer, Intern.
# •	Override work() method in each subclass to reflect their roles.


# In[7]:


class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def work(self):
        print(f"{self.name} is working")
class Manager(Employee):
    def work(self):
        print(f"{self.name} managing team operations in meeting and salary is {self.salary}")
class Developer(Employee):
    def work(self):
        print(f"{self.name} is writting and debugging code and salary is {self.salary}")
class Intern(Employee):
    def work(self):
        print(f"{self.name} is assisting with tasks and learning on the job {self.salary}")
Employee1=Manager("Harini",25000)
Employee2=Developer("Amreen",30000)
Employee3=Intern("Vasavi",40000)
Employee1.work()
Employee2.work()
Employee3.work()


# In[8]:


# Polymorphism Tasks
# Task 3: Shape Drawing
# •	Create a base class Shape with a method draw().
# •	Subclasses: Circle, Square, Triangle.
# •	Each subclass implements draw() differently.
# •	Write a function that takes a list of shapes and calls draw() on each.


# In[9]:


class Shape:
    def draw(self):
        print("drawing a shape")
class Circle:
    def draw(self):
        print("drawing a Circle")
class Square:
    def draw(self):
        print("drawing a Square")
class Triangle:
    def draw(self):
        print("drawing a Triangle")
def Shape_draw(shape):
    shape.draw()
circle= Circle()
square=Square()
triangle=Triangle()
Shape_draw(circle)
Shape_draw(square)
Shape_draw(triangle)


# In[10]:


# Task 4: Payment Gateway Simulation
# •	Base class: PaymentMethod with method pay(amount).
# •	Subclasses: CreditCard, PayPal, UPI.
# •	Each subclass implements pay() with different logic.
# •	Use polymorphism to process payments without checking the type.


# In[11]:


class PaymentMethod:
    def __init__(self, amount):
        self.amount = amount
    def pay(self):
        print(f"Paying {self.amount} using a generic method.")
class CreditCard(PaymentMethod):
    def pay(self):
        print(f"Processing {self.amount} payment via Credit Card")
class PayPal(PaymentMethod):
    def pay(self):
        print(f"Processing {self.amount} payment via PayPal")
class UPI(PaymentMethod):
    def pay(self):
        print(f"Processing {self.amount} payment via UPI")
def process_payment(paymentmethod):
    paymentmethod.pay()
paymentmethod1=CreditCard(10000)
paymentmethod2=PayPal(20000)
paymentmethod3=UPI(30000)
process_payment(paymentmethod1)
process_payment(paymentmethod2)
process_payment(paymentmethod3)


# In[12]:


# . Encapsulation Tasks
# Task 5: Bank Account
# •	Create a class BankAccount with private attributes: __balan[ce, __account_number.
# •	Add methods: deposit(), withdraw(), get_balance().
# •	Prevent direct access to __balance from outside the class.


# In[13]:


class BankAccount:
    def __init__(self, account_number,balance=0):
        self.__account_number = account_number
        self.__balance =balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number
account = BankAccount("1234567890", 5000)
account.deposit(1500)
account.withdraw(2000)
print("Final Balance:", account.get_balance())


# In[14]:


# Task 6: Student Grading System
# •	Class Student with private attributes: __name, __grades.
# •	Method add_grade(), calculate_average(), get_name().
# •	Ensure grades can only be added via method, not directly.


# In[15]:


class Student:
    def __init__(self, name):
        self.__name = name
        self.__grades = []
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade. Must be between 0 and 100.")
    def calculate_average(self):
        if self.__grades:
            return sum(self.__grades) / len(self.__grades)
        return 0
    def get_name(self):
        return self.__name
    def get_grades(self): 
        return self.__grades

s = Student("Ammu")
s.add_grade(85)
s.add_grade(90)
print("Grades:", s.get_grades())
print("Average:", s.calculate_average())
print("Name:", s.get_name())


# In[ ]:




