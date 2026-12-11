print("*** Welcome to the multiplication table ***")
number = int(input("Enter a number: "))
print(f"MUltiplicatino table for {number}:\n")

for x in range(1,13):
    result = number*x
    print(f"{number} X {x} = {result}")
