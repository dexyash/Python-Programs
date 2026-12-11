restaurant_name = "DEX RESTAURANT"

def display_menu():

    print("\n===============================")
    print("      ",restaurant_name)
    print("\n===============================")
    print("1.Burger--> ₹100")
    print("2.Pizza--> ₹150")
    print("3.French_Fries--> ₹80")
    print("4.Coffee--> ₹50")
    print("5.Pepsi--> ₹40")

def calculate_bill(choice, quantity):

    if choice == 1:
        food_item = "Burger"
        price = 100

    elif choice == 2:
        food_item = "Pizza"
        price = 150

    elif choice == 3:
        food_item = "French_Fries"
        price = 80

    elif choice == 4:
       food_item = "Coffee"
       price = 50

    elif choice == 5:
        food_item = "Pepsi"
        price = 40

    else:
        print("Invalid choice")
        return 

    total = price * quantity
    print("\n========== YOUR BILL ==========")
    print("Restaurant:", restaurant_name)
    print("Food:",food_item)
    print("Quantity:", quantity)
    print("Price:", price)
    print("Total Amount: Rs.", total)
    print("===============================")

    return total

def main():

    display_menu()

    grand_total = 0

    choice = "yes"

    while choice == "yes":
        food_choice = int(input("Enter the choice(1 to 5):"))
        if food_choice < 1 or food_choice > 5:
            print("Invalid choice!")
            continue

        quantity = int(input("Enter quantity: "))
        while quantity <= 0:
            print("Invalid quantity! Enter a positive number.")
            quantity = int(input("Enter quantity: "))

        grand_total += calculate_bill(food_choice, quantity)

        choice = input("\nAdd another item? (yes/no): ").lower()

    print("\n========== FINAL BILL ==========")
    print("Restaurant:", restaurant_name)
    print("Grand Total: Rs.", grand_total)
    print("================================")


main()