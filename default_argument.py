# #greet function
# def greet(name="Student"):

#     print("Hello",name)

# greet("Yash")

# greet()

# #DEFAULT AGE
# def introduce(name, course="Python,", city="Karwar"):

#     print("Name:",name)
#     print("course:", course)
#     print("City:", city)

# introduce("Rohit")
# introduce("Rahul", "Java")
# introduce("Aman", "Python", "Dehli")

# #function as an argument
def add(a,b):
    return(a+b)
def multiply(a,b):
    return(a*b)
def calculate(function,a,b):
    return function(a,b)

#lambda pass

result = calculate(
    lambda a, b: a-b,
    20,
    30
)

print("subtraction:",result)