"""Solutions: Modules - Q1, Q2, Q3, Q5  (Q4 is in string_utils.py + use_string_utils.py)"""

import math
import random
from collections import Counter
from datetime import date, timedelta

# Q1
print("√144 =", math.sqrt(144))
print("5! =", math.factorial(5))
print("Circle area (r=7):", round(math.pi * 7 ** 2, 2))

# Q2
random.seed(1)
rolls = [random.randint(1, 6) for _ in range(10)]
print("Dice rolls:", rolls)

# Q3
today = date.today()
print("Today:", today.strftime("%d-%m-%Y"))
print("In 100 days:", (today + timedelta(days=100)).strftime("%d-%m-%Y"))

# Q5
print("Most common letters:", Counter("mississippi").most_common(3))
