"""Solutions: Data Structures - Easy (Q1-Q4)"""

# Q1. List basics
movies = ["Inception", "Interstellar", "Avatar", "Up", "Coco"]
movies.append("Dune")
movies.remove("Avatar")
movies.sort()
print(movies, "| count:", len(movies))

# Q2. Tuple unpack
rgb = (255, 128, 0)
red, green, blue = rgb
print("Red:", red, "Green:", green, "Blue:", blue)

# Q3. Remove duplicates
numbers = [3, 1, 3, 2, 1, 5]
print(sorted(set(numbers)))

# Q4. Phone book
phone_book = {"Asha": "98765-11111", "Ravi": "98765-22222", "Meera": "98765-33333"}
phone_book["John"] = "98765-44444"          # add
phone_book["Ravi"] = "90000-00000"          # update
for name, number in phone_book.items():
    print(f"{name}: {number}")
