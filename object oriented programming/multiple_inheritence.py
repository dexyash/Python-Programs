class Father:
    def father_property(self):
        print("Father's properties")

class Mother:
    def mother_property(self):
        print("Mother's properties")

class Child(Father,Mother):
    def child_property(self):
        print("Child's properties")

child = Child()

child.father_property()
child.mother_property()
child.child_property()
