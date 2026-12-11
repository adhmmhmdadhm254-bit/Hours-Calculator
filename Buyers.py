items = []
prices = []
print("***** Welcome to iShop calculator *****\n")
number_of_items = int(input("How many items are there in your basket today? "))


if number_of_items > 0:
    print("\nLet's get to counting them .....")

    for x in range(number_of_items):
        name = input(f"Please tell me the name of the item number {x+1} ") # apple
        items.append(name)
        price = float(input(f"What is the price of {name}\n$"))
        prices.append(price)

    choice = input("Would you like to see your entire basket items? ").lower()
    if choice == "yes":
        print(f"{items}")
    see_price = input("Would you like to see how much it'll cost? ").lower()
		    if see_price == "yes":
		        print(f"\nBuying these items will cost:")
		        print(sum(prices))
        else:
            input("Press enter to exit")
    else:
        input("Press enter to exit")
else:
    print("Seems like You're not in the mood for shopping today")
