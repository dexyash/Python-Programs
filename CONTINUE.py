#BASIC EXAMPLE

for i in range(1,11):
    if i == 5:
        continue
    print


#PRINT ONLY ODD NUMBERS
num = int(input("Enter the number:"))
for i in range(num):
    if(i%2==0):
        continue
    print(i)

# EXAMPLE
numbers = [10, -5, 20 , -3, 30]
for number in numbers:
    if number < 0:
        continue
    print(number)

#EXAMPLE

for i in range(1,1000):
    if i % 3 == 0:
        continue
    print(i)