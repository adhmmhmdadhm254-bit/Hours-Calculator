import random
rock ="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper ="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors ="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

print("Welcome to the Rock, Paper, Scissors game:")

confirm = input("Press Enter to continue or type (Help)for the rules:").lower()
if confirm == "help":
    print("""
    ********* RULES *********
    1) You choose and the computer chooses
    2) Rock samashes Scissors -> Rock wins
    3) Scissors cut Paper -> Scissors win
    4) Paper covers Rock -> Paper wins\n""")

Your_choice = input("Enter your choice (rock, paper, scissors): ").lower()

if Your_choice not in ["rock", "paper", "scissors"]:
    print("Invalid choice. Please run the program again and choose rock, paper, or scissors.")
else:
    if Your_choice == "rock":
        print(f"\nYou chose:\n{rock}")
    elif Your_choice == "paper":
        print(f"\nYou chose:\n{paper}")
    else:
        print(f"\nYou chose:\n{scissors}")

    computer_choice = random.choice(["rock", "paper", "scissors"])
    if computer_choice == "rock":
        print(f"\nComputer chose:\n{rock}")
    elif computer_choice == "paper":
        print(f"\nComputer chose:\n{paper}")
    else:
        print(f"\nComputer chose:\n{scissors}")

    if Your_choice == computer_choice :
        print("It's a tie!")

    elif(
        (Your_choice=="rock" and computer_choice=="scissors") 
        or
        (Your_choice=="scissors" and computer_choice=="paper")
        or
        (Your_choice=="paper" and computer_choice=="rock")
    ):
        print(f"You Win! {Your_choice} beats {computer_choice}")
    else:
        print(f"You lose!")
