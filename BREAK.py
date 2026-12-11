for i in range(1,11):

    if i==5:
        break
    print(i)

#Find a number

numbers = [10,20,30,40,50]

for number in numbers:

    if number == 30:
        print("Number found!")
        break
print("Checking:",number)

#WHILE LOOP

while True:
    number = int(input("Enter a number:"))

    if number == 0:
        break
    print("You entered:",number)

print("Loop ended.")

#BREAK IN NESTED LOOP

for i in range(1,4):
    for j in range(1,4):
        if j ==2:
            break
        print(i,j)