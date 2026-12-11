class MotoGP:
    def start(self):
        print("MotoGP is starting...")

    def stop(self):
        print("MotoGP has stopped")

MotoGP1 = MotoGP()

MotoGP1.start()
MotoGP1.stop()

#MAGIC METHOD EXAMPLE

class Student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll

s = Student("RJ",101)

print(s.name)
print(s.roll)

#Example with start and stop

class Student:
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll

    def __str__(self):
        return f"Student Name:{self.name},Roll:{self.roll}"

s = Student("RJ",101)
print(s)

#PARENT CLASS OR INHERITANCE CLASS
#Parent class
class Driver:
    def driver(self):
        print("Driver is driving")

#Child class

class MotoGP(Driver):
    def fastdrive(self):
        print("MotoGP driver is driving.")

#Object creation

s = MotoGP()

s.fastdrive()
s.driver()

#another example

#Parent class
class Driver:
    def driver(self):
        print("Driver is driving")

#Child class

class MotoGP(Driver):
    def fastdrive(self):
        print("MotoGP driver is driving.")

class Redbull(Driver):
    def fastestdriver(self):
        print("Redbull rides Dugati panigale V4")

#Object creation

s1 = MotoGP()
s2 = Redbull()

s1.fastdrive()
s2.fastestdriver()

s1.driver()
s2.driver()


#Task(create class of student define study and print student is studing)

#class methods
class Student:
    college = "LTSU"

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college


print(Student.college)
Student.change_college(print("enter the name to change:"))
print(Student.college)


#magic method

class Student:

    college = "SIT"

    def __init__(self,name):
        self.name = name

student1 = Student("Rohit")
student2 = Student("Rahul")

print(student1.name)
print(student1.college)

print(student2.name)
print(student2.college)