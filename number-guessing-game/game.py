import random

# OUTER LOOP: Keeps the entire application running for multiple rounds
while True:
    # A fresh random number is generated at the start of every new round
    secret_number = random.randint(1, 100)
    print("\n" + "="*52)
    print("New round started! Guess a number between 1 and 100.")
    print("="*52)

    # INNER LOOP: Handles the user's multiple guesses for this current round
    while True:
        number = input("Guess the correct number: (or type 'quit'): ")
        
        # 1. First, check if user wants to quit
        if number.lower() == "quit":
            print(f"Thanks for playing! The number was {secret_number}.")
            break # Breaks the INNER guess loop
            
        try:
            # 2. Convert to integer now that we know they didn't type 'quit' 
            user_guess = int(number)
            if user_guess > secret_number: 
                print("Number is too high")
            elif user_guess < secret_number:
                print("Number is too low")
            else: 
                print("Correct!")
                break # Breaks the INNER guess loop because they won
                
        except ValueError:
            # This catches letters or symbols that aren't the word 'quit'
            print("Invalid input! Please enter a valid number or type 'quit' ")

    print("-" * 52)

    # CHOICE LOOP: Strictly handles the "play again" prompt after a round ends
    while True:
        play_again = input("Do you want to play another game? (yes/no): ").lower()
        
        if play_again == "yes":
            continue # Breaks the CHOICE loop, sending Python back to the top of the OUTER loop
        elif play_again == "no":
            print("Thanks for playing! Goodbye")
            exit() # Closes the entire game program completely
        else:
            print("Error: Invalid response. Type 'yes' or 'no' completely.")
