field = [["🍀", "🍀", "🍀"],["🍀", "🍀", "🍀"],["🍀", "🍀", "🍀"]]

print("Welcome to place the rabbit")
print(f"{field[0]}\n{field[1]}\n{field[2]}\n")
print("Where should the rabbit go? 🐇")

position = input("Please choose a row and a column: ")
row = int(position[0])
column = int(position[1])
field[row-1][column-1] = "🐇"

print("\nSuccess .....\n")

print(f"{field[0]}\n{field[1]}\n{field[2]}\n")
