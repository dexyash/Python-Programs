class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show_details(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    def check_result(self):
        if self.marks >= 30:
            print("Pass")
        else:
            print("Fail")

student = Student("Rohit", 95)

student.show_details()

student.check_result()