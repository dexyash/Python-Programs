# class ATM:
#     def withdraw(self, amount):
#         print("Withdrawal processing....")

# atm = ATM()

# atm.withdraw(500)

# #Abstraction base class ABC MODULE

# from abc import ABC, abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# dog = Dog()
# dog.sound()


# #write a python program to create rectangle class with lenght and width as an instance attributes and two methods are area that return area value and returns perimeter value

# class Rectangle:

#     def __init__(self,lenght,width):
#         self.lenght = lenght
#         self.width = width

#     def area(self):
#         return self.lenght * self.width

#     def perimeter(self):
#         return 2*(self.lenght + self.width)

# rect = Rectangle(10,5)

# print("area",rect.area())
# print("Perimeter",rect.perimeter())

# #create a bank account class with balance attribute and two methods 
# #1.deposit(amount) adds fund to balance
# #2.Withdraw(amount) deducts the funds but prevent the balance from going below zero

# class BankAccount:
#     def __init__(self, balance=0):
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#         else:
#             print("Insufficient funds")

# account = BankAccount(300)
# account.deposit(50)
# account.withdraw(200)
# account.withdraw(40)
# print(account.balance)


#create a class with user account with private password attitudes providing
#the method to change the password only when old password is correct

# class User_account:
#     old_password = "1234pan"
#     new_password = None 

#     @classmethod
#     def change_password(cls):
#         x = input("Enter the old password: ")
        
#         if x == cls.old_password:
#             print("Valid user")
#             cls.new_password = input("Enter the new password: ")
#             cls.old_password = cls.new_password  
#             print("Password changed successfully!")
#         else:
#             print("You cannot change the password")

# User_account.change_password()

# print("Current password:", User_account.new_password)


#create a product class with a price property the price should not accept negetive values

class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = 0
        self.set_price(price)

    def set_price(self,new_price):
        if new_price < 0:
            print("Price cannot be negative")
        else:
            self.set_price=new_price

    def get_price(self):
        self.get_price

book = Product("Python book", 950)
print(book.name, "costs:", book.get_price()) 

book.set_price(-50)
print("Price after invalid attempt:", book.get_price()) 

book.set_price(400)
print("New valid price:", book.get_price()) 


#create an abstrat shape class with an area() method.
#create a circle and rectangle classes that provide this own implementation