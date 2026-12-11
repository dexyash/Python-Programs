num = int(input("Enter the number:"))
if(num>0):
    print("the number is positive")
else:
    print("The number is negative")

#WHETHER IT IS ODD OR EVEN
num = int (input("Enter the number:"))
if(num%2==0):
    print("The given number is even.")
else:
    print("The given number is odd")

#eligible for voting

age = int(input("Enter the age:"))
for i in range(1):
    if(age>18):
        print("Eligible for voting")
        break
    else:
        print("Not Eligible")


#Pass the exam
student = int(input("Enter the number of students:"))
for i in range(student):
    name = str(input("Enter the name:"))
    marks = int(input("Enter the marks:"))
    if (marks>35):
        print("Passed!")
    else:
        print("Failed")

#Greater number

num1 = int(input("Enter the number1:"))
num2 = int(input("Enter the number2:"))
if(num1>num2):
    print(num1,"is greater than",num2)
else:
    print(num2,"is greater than",num1)
