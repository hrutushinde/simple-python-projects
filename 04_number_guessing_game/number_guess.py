import random
number = random.randint(1 , 100)
print("___NUMBER GUESSING GAME___")
print("Guess a no. between 1-100")

while True:

    guess = int(input("Guess the number : "))

    if guess<1 or guess >100:
        print("Choose between 1-100 only")
    if guess < number :
        print("Too low, try again")
    elif guess > number :
        print("Too high , try again")
    else:
        print("Correct Guess !")
        break