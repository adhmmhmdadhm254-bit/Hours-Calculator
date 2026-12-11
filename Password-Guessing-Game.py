import random
guess_number = int(input("Enter a 4-digit PIN code: "))
computer_guess_number = random.randint(1000,9999)

if len(str(guess_number)) != 4:
    print("Please enter 4 digits")

elif guess_number == computer_guess_number :
    print("Success! PIN Code matched.")

else:
    print("failure! PIN code did not match.")
    print(f"The Computer generated this PIN: {computer_guess_number}")
