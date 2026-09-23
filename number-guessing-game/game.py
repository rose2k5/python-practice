import random

secret_number = random.randint(1, 100)
number = input("Guess the correct number: ")

user_guess = int(number)
if user_guess > secret_number: 
    print("Number is too high")
elif user_guess < secret_number:
    print("Number is too low")
else: 
    print("Correct, play again or type quit to exist")


   