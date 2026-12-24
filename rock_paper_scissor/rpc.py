import random
choice = ["rock" , "paper" , "scissors"]
print("___ROCK PAPER SCISSORS GAME___")

while True:
    comp = random.choice(choice)
    user = input("enter your choice : ").lower()
    if user == "exit":
        print("ThankYou for playing !")
        break
    if user not in choice:
        print("invalid choice")
        continue
    print("Computer chooses :" ,comp)

    if user == comp:
        print("Draw")

    elif user == "rock" and comp == "scissor":
        print("you win")
    elif user == "paper" and comp == "rock":
        print("you win")
    elif user == "scissor" and comp == "paper":
        print("you win")
    else: 
        print("Computer wins")