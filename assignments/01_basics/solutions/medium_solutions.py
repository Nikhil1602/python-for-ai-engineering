"""Solutions: Python Basics - Medium (Q5-Q8)"""

# Q5. Temperature converter
celsius = 37.5
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C = {fahrenheit:.1f}°F")

# Q6. Initials
full_name = "ada lovelace byron"
parts = full_name.split()                 # ['ada', 'lovelace', 'byron']
initials = ""
for part in parts:
    initials += part[0].upper() + "."
print("Initials:", initials)
# One-line version:  ".".join(p[0].upper() for p in parts) + "."

# Q7. Simple interest
principal = 10000
rate = 7.5
time_years = 3
interest = principal * rate * time_years / 100
print(f"Interest: {interest:.2f}")
print(f"Final amount: {principal + interest:.2f}")

# Q8. String surgery
email = "student.name@example.com"
at_position = email.find("@")
username = email[:at_position]
domain = email[at_position + 1:]
print("Username:", username)
print("Domain:", domain)
# Shorter: username, domain = email.split("@")
