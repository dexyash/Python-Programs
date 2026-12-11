#VALID USER OR NOT
username = "ADMIN"
password = 1234
username = str(input("Enter the username:"))
if(username==username):
    password = int(input("Enter the password:"))
    if(password==password):
        print("valid user")
    else:
        print("Invalid user")

#HAS ID OR NOT
age = int(input("Enter the age:"))
has_id = True

if age>=18:
    print("Age is valid")

    if has_id:
        print("ID is available")
    else:
        print("ID is not available")
