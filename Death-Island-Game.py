print("""
──▄────▄▄▄▄▄▄▄────▄───
─▀▀▄─▄█████████▄─▄▀▀──
─────██─▀███▀─██──────
───▄─▀████▀████▀─▄────
─▀█────██▀█▀██────█▀──

""")

print("Welcome to my island!")
print("There are doors in front of you. 🚪 a red door and 🚪 a blue door")

chose_door = input("which door do you want to open?").lower()
if chose_door == "blue":
    print("Oops! You chose the crocodile door.")
    print("Game over! 🐊🐊🐊")

elif chose_door == "red":
    print("Great! now you entered a room.")
    print("You found three boxes: 🎁 white, 🎁 black, 🎁 green")

    chose_box = input("Which box do you open?").lower()
    if chose_box == "white":
        print("Oops! You opened a box filled with snakes 🐍🐍🐍")

    elif chose_box == "black":
        print("Oops! You opened a box filled with spiders 🕸️🕸️🕸️")

    elif chose_box == "green":
        print("Congratulations! You found the treasure! 💰💰💰")

    else:
        print("Invalid Choice! 🤷‍♂️♂️🤷‍♂️♂️🤷‍♂️♂️")

else:
    print("Invalid Choice! 🤷‍♂️♂️🤷‍♂️♂️🤷‍♂️♂️")
