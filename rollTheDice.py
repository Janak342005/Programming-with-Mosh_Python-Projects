import random


while True:
    userAsk = str(input("Would you like to roll the dice? y/n: "))

    if userAsk.lower() == "y":
        randomDiceNumGeneratorOne = random.randint(1, 6)
        randomDiceNumGeneratorTwo = random.randint(1,6)
        print(f"({randomDiceNumGeneratorOne},{randomDiceNumGeneratorTwo})")
        userResponse = 'y'
    elif userAsk.lower() == "n":
        print("Thank you playing.")
        break
    else:
        print("Choose correctly")


    