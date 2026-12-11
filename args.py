def add(*numbers):
    print(numbers)

add(10, 20)

add(10, 20, 30)

add(1, 2, 3, 4, 5)

#sum using arguments

def add_numbers(*numbers):

    total = 0

    for number in numbers:
        total = total + number

    return total

print(add_numbers(10,20))
print(add_numbers(10,20,30))
print(add_numbers(1,2,3,4,5))

#arqs is a tuple

def show(*values):

    print(values)
    print(type(values))

show(10,20,30)

#args is a list
list1=[10,20,30]
def show(*list1):
    list1 = list(list1)
    print(list1)
    print(type(list1))

show(*list1)