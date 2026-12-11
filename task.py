def guessing_game():
    secretnumber = 15
    for attempt in range(3):
        x=int(input("Guess the number"))
        if x==secretnumber:
            print("You won")
            break
        else:
            print("Try again")
    else:
        print("Your chances are over")
guessing_game()
