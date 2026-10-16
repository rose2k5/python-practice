# Number Guessing Game

A command-line game where the player tries to guess a randomly generated number between 1 and 100.

## Features
- Random number generation each round
- Feedback on each guess (too high / too low)
- Tracks and displays how many guesses it took to win
- Limited attempts per round (7 guesses max)
- Option to quit mid-round
- Play multiple rounds without restarting the program
- Handles invalid input (non-numeric guesses) without crashing

## How to Run
```bash
python3 game.py
```

## Example
```
====================================================
New round started! Guess a number between 1 and 100.
====================================================
Guess the correct number: (or type 'quit'): 50
Number is too high
Guess the correct number: (or type 'quit'): 25
Number is too low
Guess the correct number: (or type 'quit'): 37
Correct! It took you 3 guesses.
----------------------------------------------------
Do you want to play another game? (yes/no): no
Thanks for playing! Goodbye
```