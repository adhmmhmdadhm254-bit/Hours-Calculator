import random
print("Welcome to the Coin Guessing Game!")
print("Choose a method to toss the coin:")
print("""1. Using random.random()
2. Using random.randint()""")

choice_number = int(input("Enter your choice (1 or 2): "))

if choice_number == 1 or choice_number == 2:
    if choice_number == 1:
        computer_random = random.random()
        if computer_random >= 0.5:
            computer_result = "Heads"
        else:
            computer_result = "Tails"

    else:
        computer_random = random.randint(0,1) # ينفع اختصار if random.randint(0,1) == 0:
        if computer_random == 0:
            computer_result = "Heads"
        else:
            computer_result = "Tails"

    guessing = input("Enter your Guess (Heads or Tails): ").lower()
    if guessing == "heads" or guessing == "tails":
        if guessing == computer_result.lower():
            print("Congratulations! You won!")
        else:
            print("Sorry, you lost!")
        print(f"The computer's coin toss result was: {computer_result}")

    else:
        print("Invalid choice. Please select either (Heads or Tails)")
else:
    print("Invalid choice. Please select either 1 or 2.")
