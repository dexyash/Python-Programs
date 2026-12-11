#CURRENCY CALCULATOR
print("1. INR to USD")
print("2. INR to YEN")
print("3. INR to EUR")
print("4. INR to DHR")

choice = int(input("Enter your choice: "))
amt = float(input("Enter amount: "))

if choice == 1:
    result = amt * 0.011
    print("Amount in USD:", result)

elif choice == 2:
    result = amt * 1.73
    print("Amount in YEN:", result)

elif choice == 3:
    result = amt * 0.0095
    print("Amount in EUR:", result)

elif choice == 4:
    result = amt * 0.040
    print("Amount in DHR:", result)

else:
    print("Invalid")