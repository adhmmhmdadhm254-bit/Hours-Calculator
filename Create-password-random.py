#                              # حل المشروع بطرقتي

import random
import string
print("Welcome to the Password Generator!")
length = int(input("Enter the total number of characters in the password: "))
letters = int(input("Enter the number of letters in the password: "))
numbers = int(input("Enter the number of numbers in the password: "))
symbols = int(input("Enters the number of symbols in the password: "))
sums = letters + numbers + symbols

list_generated = []
if length != sums:
    print("Invalid input. The sum of letters, numbers,and symbols doesn't match the password.")

else:
    letter = random.choices(string.ascii_letters, k = letters)
    number = random.choices(string.digits, k = numbers)
    symbol = random.choices(string.punctuation, k = symbols)
    
    list_generated.extend(letter)
    list_generated.extend(number)
    list_generated.extend(symbol)

    random.shuffle(list_generated)
    print(f"Generated Password: {''.join(list_generated)}")
                                       
    

                                       #حل بطريقة اخري 
                                       
                                       
import random
import string
print("welcome to the password Generator!")

total_numbers = int(input("enter the total number of characters in the password: "))
letters = int(input("Enter the number of letters in the password: "))
numbers = int(input("Enter the number of numbers in the password: "))
symbols = int(input("Enter the number of symbols in the password: "))

world_password = []

if total_numbers != (letters+numbers+symbols):

    print("Invalid input. The sum of letters , numbers, and symbols doesn't match the password.")

else:
    ascii_letters = random.choices(string.ascii_letters ,k = letters)
    world_password+= ascii_letters

    digits = random.choices(string.digits ,k = numbers)
    world_password += digits

    punctuation = random.choices(string.punctuation ,k = symbols)
    world_password += punctuation

    randoms = random.choices(world_password , k=total_numbers)
    join = "".join(randoms)

    print(f"Generated password: {join}")


                           # حل المشروع بطريقة اخري
import string
import random
print("Welcome to the Password Generator!")
length = int(input("Enter the total number of characters in the password: "))
num_letters = int(input("Enter the number of letters in the password: "))
num_numbers = int(input("Enter the number of numbers in the password: "))
num_symbols = int(input("Enters the number of symbols in the password: "))

if length != (num_letters +  num_numbers + num_symbols):
    print("Invalid input. The sum of letters, numbers,and symbols doesn't match the password.")

else:
    letter = string.ascii_letters
    number = string.digits
    symbol = string.punctuation
    
    password_chars = (
        random.choices(letter, k=num_letters)+
        random.choices(number, k=num_numbers)+
        random.choices(symbol, k=num_symbols)
    )

    random.shuffle(password_chars)
    password = ''.join(password_chars)
    print(f"Generated Password: ", password)
    
