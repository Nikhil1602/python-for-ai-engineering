"""
Project 1: Number Guessing Game - solution
Run:  python main.py
"""

import random

MAX_ATTEMPTS = 7


def ask_for_number(prompt):
    """Keep asking until the user types a valid whole number."""
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please type a whole number.")


def play_round(low=1, high=100):
    secret = random.randint(low, high)
    print(f"\nI'm thinking of a number between {low} and {high}. You have {MAX_ATTEMPTS} tries.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = ask_for_number(f"Attempt {attempt}: your guess? ")
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! 🎉 You got it in {attempt} attempt(s).")
            return True

    print(f"Out of attempts! The number was {secret}.")
    return False


def main():
    print("=== Number Guessing Game ===")
    while True:
        level = input("Choose difficulty - (e)asy 1-50, (n)ormal 1-100, (h)ard 1-500: ").lower()
        high = {"e": 50, "h": 500}.get(level, 100)
        play_round(1, high)
        if input("Play again? (y/n): ").lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
