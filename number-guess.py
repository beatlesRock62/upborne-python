import random
number = random.randint(1,20)
guess = int(input("I'm thinking of a number between 1 and 20. What is it?"))
while guess != number:
    if guess < number:
        print("Your number was to low.")
    else:
        print("Your number was to high.")
    guess = int(input("Please try again."))
print("Congratulations, you guessed correctly!")
