"""
Topic: while Loops
------------------
What is it?   Repeat code AS LONG AS a condition is True.
Why need it?  When you don't know in advance how many times to repeat.
Real world:   Keep training while the loss is still too high.

Run me:  python 03_while_loop.py
"""

# 1) Basic while loop
count = 1
while count <= 5:
    print("Count is", count)
    count += 1        # IMPORTANT: change the variable, or the loop never ends!

# 2) Countdown
seconds = 3
while seconds > 0:
    print(seconds, "...")
    seconds -= 1
print("Lift off!")

# 3) Loop until a goal is reached
savings = 0
months = 0
while savings < 1000:
    savings += 150
    months += 1
print(f"It took {months} months to save {savings}.")

# 4) Real-world example: train until the loss is small enough
loss = 1.0
step = 0
while loss > 0.1:
    loss = loss * 0.7          # pretend each step reduces the loss by 30%
    step += 1
    print(f"Step {step}: loss = {loss:.3f}")
print("Training finished!")

# 5) Infinite loop with a break (used for menus and chatbots)
#    Here we simulate user messages instead of using input().
messages = ["hi", "how are you?", "bye"]
position = 0
while True:
    message = messages[position]
    print("User:", message)
    if message == "bye":
        print("Bot: Goodbye!")
        break                   # exit the loop
    print("Bot: I heard you say", repr(message))
    position += 1
