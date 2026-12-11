marks = int(input("Enter the marks:"))
if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")


#NUMBER CHECK

number = int(input("Enter a number:"))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


#SIMPLE CALCULATOR

a = float(input("Enter first number:"))
b = float(input("Enter second number:"))

operator = input("Enter the operator(+,-,/,*):")

if operator == "+":
    print("Result:",a + b)

elif operator == "-":
    print("Result:",a - b)

elif operator == "/":
    print("Result:",a / b)

elif operator == "*":
    print("Result:",a * b)

else:
    print("Invalid Operator")


