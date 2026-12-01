# question 1
class Student:
    def __init__(self,name,roll_number,class_name):
        self.name = name 
        self.roll_number = roll_number
        self.class_name = class_name

    def Details(self):
        print(f"Student Details:\nName: {self.name}\nRoll number: {self.roll_number}\nClass: {self.class_name}")

student1 = Student(input("Enter Name: "), int(input("Enter Roll number: ")), input("Enter Class: "))

student1.Details()



# Question 2
class Manager:
    def __init__(self, name, Department, Salary):
        self.name = name
        self.Department = Department
        self.Salary = Salary

    def Employee_details(self):
        print(f"Emp_1.name: {self.name}\nEmp_1.department: {self.Department}\nEmp_1.salary: {self.Salary}")

Emp_1 = Manager(input("Enter Name: "), input("Enter Department: "), int(input("Enter salary: ")))
Emp_1.Employee_details()



# question 3
class Book:
    def __init__(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year

    def Details(self):
        print(f"Title: {self.title}\nAuthor: {self.author}\nYear {self.year}")

book1 = Book(input("Enter BOOK title: "), input("Enter Author: "),int(input("Enter Year: ")))
book1.Details()



# question 4
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def car_details(self, label):
        print(f"{label}: {self.brand} - {self.color}")

brand1 = input("Enter Car1 Name: ")
color1 = input("Enter Car1 color: ")
brand2 = input("Enter Car2 Name: ")
color2 = input("Enter Car2 color: ")
new_color1 = input("Enter Car1 new color: ")

car1 = Car(brand1, color1)
car2 = Car(brand2, color2)

car1.color = new_color1

car1.car_details("car1")
car2.car_details("car2")



# question 5
class Student:
    def __init__(self, name, grade, percentage , House_attributes):
        self.name = name
        self.grade = grade
        self.percentage = percentage
        self.House_attributes = House_attributes

    def Student_details(self):
        print(f"{self.name} is in {self.grade} with {self.percentage} in {self.House_attributes} house.")

for i in range(2):
    students = Student(input("Enter name: "), int(input("Enter Grade: ")), int(input("Enter Percentage: ")), input("Enter House: "))
    students.Student_details()
                       


# question 6
class Employee:
    def __init__(self,name,employee_id,salary,department):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.department = department

    def employee_details(self):
        print(f"{self.name} ({self.employee_id}) - {self.department} - {self.salary}")

lst = []
n = int(input("Enter how much Employee works:  "))
for i in range(n):
    data = Employee(input("Enter Name: "), input("Enter Employee id: "), int(input("Enter Salary: ")), input("Enter Department: "))
    lst.append(data)

for data in lst:
    data.employee_details()



# question 7
class Player:
    def __init__(self, name, sport, jersey, team_name):
        self.name = name
        self.sport = sport
        self.jersey = jersey
        self.team_name = team_name
    def Details(self):
        print(f"{self.name} plays {self.sport} for {self.team_name} with jersey {self.jersey}.")

player1 = Player(input("Enter name: "), input("Enter Sport: "), int(input("Enter jersey: ")), input("Enter Team name: "))
player1.Details()



# question 8
class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def Details(self):
        print(f"{self.brand}: {self.price}")

lst = []
for i in range(3):
    data = Mobile(input("Enter name: "), int(input("Enter Price: ")))
    lst.append(data)

for data in lst:
    data.Details()



# question 9
class Student:
    def __init__(self,name,roll_number,grade):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade
    
    def details(self):
        print(f"Student Details: \n{self.name}\n{self.roll_number}\n{self.grade}")

obj1 = Student(input("Enter name: "), int(input("Enter Roll Number: ")), input("Enter Grade: "))
obj1.details()



# question 10
class Employee:
    def __init__(self,name,monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def Yearly_salary(self):
        print(f"Employee: {self.name}\nAnnual Salary: {self.monthly_salary*12}")

obj1 = Employee(input("Emter Name: "), int(input("Enter Monthly Salary: ")))
obj1.Yearly_salary()



# question 13
class Student:
    def __init__(self, name, age=18):
        self.name = name
        self.age = age

name1 = input().strip()
name2 = input().strip()
age2 = int(input().strip())

s1 = Student(name1)
s2 = Student(name2, age2)

print(f"{s1.name}: {s1.age}")
print(f"{s2.name}: {s2.age}")



#  question 14
class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth

    def total(self):
        print(f"Area: {self.length * self.breadth}\nPerimeter: {2 * (self.length + self.breadth)}")

obj_1 = Rectangle(int(input("Enter Lenght: ")),int(input("Enter Breadth: ")))
obj_1.total()



# question 16
class Student:
    def __init__(self, name , school_name = "City School"):
        self.naem = name
        self.school_name = school_name

obj1 = Student(input("Enter Name of first Student:  "))
obj2 = Student(input("Enter Name of Second Student: "))
new_name_school = input("Enter new name of school: ")

print(obj1.school_name)
print(obj2.school_name)

obj1.school_name = new_name_school
obj2.school_name = new_name_school

print(obj1.school_name)
print(obj2.school_name)



# question 17
class Ticket:
    count = 0
    def __init__(self,name):
        self.name = name
        Ticket.count += 1
        self.Total_Tickets = Ticket.count

a = Ticket(input())
b = Ticket(input())
c = Ticket(input())

print(c.Total_Tickets)


