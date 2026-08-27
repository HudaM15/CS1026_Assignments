# Name: Huda Mohiuddin
# Date: Monday, February 2, 2026.
# This program implements a Bulls and Cows game.
# The computer generates a random five-digit puzzle using unique digits.
# The player has six attempts to guess the puzzle, receiving feedback
# about bulls (correct digit and position) and cows (correct digit, wrong position).

import random

# Generate a five-digit puzzle using unique digits from 1 to 9
puzzle = ""

while len(puzzle) < 5:
    digit = str(random.randint(1, 9))
    if digit in puzzle:
        continue
    else:
        puzzle += digit

# Define the game statistics
guesses_remaining = 6
tracking = "-----"
solved = False

# Main game loop
while guesses_remaining > 0 and not solved:
    guess = input(
        f"Guess a five-digit number ({guesses_remaining} guesses remaining): "
    )

    valid = True

    # Validate length and allowed digits
    if len(guess) != 5:
        print("Please enter a five-digit number.")
        print("This will not count against your number of guesses.")
        valid = False

    else:
        for letter in guess:
            if not letter.isdecimal() or letter == "0":
                print("Please only include the digits 1 through 9 in your guess.")
                print("This will not count against your number of guesses.")
                valid = False
                break

    # Ensure all digits are unique
    if valid:
        for i in range(len(guess)):
            if guess[i] in guess[i + 1:]:
                print("Any digit can only appear once in your guess.")
                print("This will not count against your number of guesses.")
                valid = False
                break

    if not valid:
        print()
        continue

    guesses_remaining -= 1

    bulls = ""
    cows = ""

    # Identify bulls and cows
    for i in range(5):
        if guess[i] == puzzle[i]:
            bulls += guess[i]
            tracking = tracking[:i] + guess[i] + tracking[i + 1:]
        elif guess[i] in puzzle:
            cows += guess[i]

    # Check for a win
    if tracking == puzzle:
        print(f"Congratulations! You solved the puzzle in {(6 - guesses_remaining)} guess(es)!")
        print(f"The answer was {puzzle}.")
        solved = True
        break

    # Check for a bulls and cows
    if bulls:
        print(f"You found {len(bulls)} bull(s): " + " and ".join(bulls) + ".")
    else:
        print("You did not find any bulls.")

    if cows:
        print(f"You found {len(cows)} cow(s): " + " and ".join(cows) + ".")
    else:
        print("You did not find any cows.")

    print(tracking)
    print()

# Display losing message if puzzle was not solved
if tracking != puzzle:
    print("Sorry, but you did not solve the puzzle.")
    print(f"The answer was {puzzle}.")
