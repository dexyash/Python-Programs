class Student:

    def __init__(self,name,age):
        self.name = name
        self.age = age

student1 = Student("Rohit",30)
student2 = Student("Rahul",40)

print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)

#each object has its own value

student1.age = 25

print(student1.age)
print(student2.age)