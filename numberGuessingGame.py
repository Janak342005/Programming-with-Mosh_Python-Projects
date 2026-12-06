# Ask user for a random number 
# Let the computer guesse it.
import random

numberRange = 10
print("Think of a number between 1 - 10")
num = [1,2,3,4,5,6,7,8,9,10]

while True:



  numberGuesser = random.choice(num)
  
  userAsk = str(input(f"Is this your number {numberGuesser} : y/n - "))

  if userAsk.lower() == "y":
    print("Im gonna steal your job soon")
    break
  elif userAsk.lower() == 'n':
    print(num)
    print("Im gonna get it right soon just you wait human")
    num.remove(numberGuesser)
  else:
    print("Have you forgotten your own choice")
