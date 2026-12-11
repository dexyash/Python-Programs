# number = 10

# def change_number():
#     #this create a local variable
#     #instead of modifing th eglobal one

#     number = 20

#     print("Inside:", number)

# change_number()

# print("Outside:",number)

# #EXAMPLE
# def calculate():
#     result = 10+30
#     print(result)
# calculate()
# #lambda function
# check_even = lambda number: number % 2 == 0

# print(check_even(100000000000000000000))

# print(check_even(7))

# #EXAMPLE
# def student_details(name, age, course):
#     print("Name:",name)
#     print("Age:",age)
#     print("Course:",course)

# student_details(
#     name="Rohit",
#     age=21
#     )

# #normal function

# square = lambda number: number * number
# print(square(5))

# #add two number
# add = lambda a,b: a+b
# print(add(10,30))

# #divide
# def divide(a,b):
#     return a/b 

# print(divide(10,2))
# print(divide(2,10))

# #count down
# def countdown(number):

#     if number == 0:
#         return
#     print(number)
#     countdown(number - 1)

# countdown(5)

# #factorial

def factorial(number):
    if number == 0 or number == 1:
        return 1
    return number * factorial(number-1)
print(factorial(5))

