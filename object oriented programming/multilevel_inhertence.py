class Grandparents:
    def grandparents_method(self):
        print("Grandparent method")

class Parents:
    def parent_method(self):
        print("Parents method")

class Child(Grandparents,Parents):
    def child_method(self):
        print("Child's method")

child = Child()

child.grandparents_method()
child.parent_method()
child.child_method()