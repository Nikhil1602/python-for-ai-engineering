"""Solutions: Control Flow - Medium (Q5-Q8)"""

# Q5. FizzBuzz
for n in range(1, 31):
    if n % 3 == 0 and n % 5 == 0:      # check "both" FIRST
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)

# Q6. BMI calculator
weight = 68
height = 1.72
bmi = weight / height ** 2
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"
print(f"BMI: {bmi:.1f} -> {category}")

# Q7. Count vowels
sentence = "Artificial Intelligence is the future"
vowel_count = 0
for letter in sentence.lower():
    if letter in "aeiou":
        vowel_count += 1
print("Vowels:", vowel_count)

# Q8. Guess the number
secret = 42
guesses = [10, 50, 40, 42, 7]
tries = 0
while tries < len(guesses):
    guess = guesses[tries]
    tries += 1
    if guess < secret:
        print(guess, "-> Too low")
    elif guess > secret:
        print(guess, "-> Too high")
    else:
        print(guess, "-> Correct!")
        break
print("Tries:", tries)
