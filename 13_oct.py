# Student 
class StudentInfo:
    school_name = "RAHIM PUBLIC SCHOOL"

    def __init__(self, name, roll_no, grade):  # Corrected __init__
        self.name = name
        self.roll_no = roll_no
        self.grade = grade

    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Grade: {self.grade}")
        print(f"School: {StudentInfo.school_name}")


# Usage
s1 = StudentInfo("NAZIA", 44, "12th")
s1.display_info()

print() 


# Assignment 
# Book Class
class Book:
    def __init__(self, title, author):  # Corrected __init__
        self.title = title
        self.author = author

    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")

# Usage
b1 = Book("Python Basics", "Abdul Samad")
b1.display()

print()


# Calculator 
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

# Usage
calc = Calculator()
print("Add:", calc.add(10, 5))
print("Subtract:", calc.subtract(10, 5))
print("Multiply:", calc.multiply(10, 5))
print("Divide:", calc.divide(10, 5))

print()


# Student Class 
class Student:
    def __init__(self, name, marks):  # Corrected __init__
        self.name = name
        self.marks = marks

    def check_pass_fail(self):
        if self.marks >= 80:
            print(f"{self.name} Passed")
        else:
            print(f"{self.name} Failed")

# Usage
s2 = Student("Nazia", 89)
s2.check_pass_fail()





# circle
class Circle:
    def __init__(self, radius):  # Corrected to __init__
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius


# Example
c = Circle(5)
print("Area:", c.area())
print("Circumference:", c.circumference())




#  Employees
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, percent):
        self.salary = self.salary + (self.salary * percent / 100)

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


# Example
emp = Employee("Nazia", 50000)
emp.display()

emp.increase_salary(10)
print("\nAfter 10% increase:")
emp.display()
