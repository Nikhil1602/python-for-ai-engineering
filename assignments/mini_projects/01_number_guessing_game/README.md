# Project 1: Number Guessing Game 🟢

## The task
The computer picks a secret number between 1 and 100. The player keeps guessing until they get it.

## Requirements
- Use `random.randint(1, 100)` for the secret number.
- After each guess print **"Too low"**, **"Too high"** or **"Correct!"**.
- Count the attempts and show them at the end.
- If the player types something that's not a number, show a message and let them try again (don't crash).
- Give the player a maximum of 7 attempts.

## Bonus ⭐
- Ask "Play again? (y/n)" at the end.
- Let the player choose a difficulty: easy (1–50), hard (1–500).

## Hints
- Use `while` for the guessing loop and `break` when correct.
- `try: int(text) except ValueError:` for safe input.

## Concepts practised
`input()` · `int()` · `while` · `if/elif/else` · `break` · `random` · `try/except`
