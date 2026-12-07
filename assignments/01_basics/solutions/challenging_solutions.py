"""Solutions: Python Basics - Challenging (Q9-Q10)"""

# Q9. Receipt printer
item1, qty1, price1 = "Notebook", 2, 50.0
item2, qty2, price2 = "Pen", 5, 10.0
item3, qty3, price3 = "Bag", 1, 799.0

subtotal = qty1 * price1 + qty2 * price2 + qty3 * price3
tax = subtotal * 0.18
total = subtotal + tax

print(f"{'Item':<10}{'Qty':>5}{'Price':>9}")
print(f"{item1:<10}{qty1:>5}{price1:>9.2f}")
print(f"{item2:<10}{qty2:>5}{price2:>9.2f}")
print(f"{item3:<10}{qty3:>5}{price3:>9.2f}")
print("-" * 24)
print(f"{'Subtotal:':<15}{subtotal:>9.2f}")
print(f"{'Tax (18%):':<15}{tax:>9.2f}")
print(f"{'Total:':<15}{total:>9.2f}")

# Q10. Seconds converter
total_seconds = 98765
days = total_seconds // 86400          # 86400 seconds in a day
remaining = total_seconds % 86400
hours = remaining // 3600
remaining = remaining % 3600
minutes = remaining // 60
seconds = remaining % 60
print(f"{days} day(s), {hours} hour(s), {minutes} minute(s), {seconds} second(s)")
