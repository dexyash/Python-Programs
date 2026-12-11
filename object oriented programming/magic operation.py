class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):

        return f"{self.name} - {self.age}"

    def __len__(self):
         return self.age

student = Student("Rohit",23)
   
print(student)

print(len(student))

#Task

class Employee:

    def __init__(self, name, joining_date, salary, dob):
        self.name = name
        self.joining_date = joining_date
        self.salary = salary
        self.dob = dob

    def __str__(self):

        return f"{self.name} - {self.joining_date} - {self.salary} - {self.dob}"

employee = Employee("Rohit",23/12/26,"₹40000",12/11/1999)
   
print(employee)
