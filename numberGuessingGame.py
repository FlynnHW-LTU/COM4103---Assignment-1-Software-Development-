import random

def generateRandomNumber():
    randomNumber = random.randint(1,100)
    return randomNumber

def userGuess():
    randomNumberInt = generateRandomNumber()
    userGuess = int(input("Guess the random number (1 to 100): "))
    if userGuess == randomNumberInt:
        print("Correct!")
    else:
        print(f"Incorrect, the number is {randomNumberInt}.")

userGuess()