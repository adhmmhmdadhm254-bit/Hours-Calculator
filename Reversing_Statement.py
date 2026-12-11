#المشروع الاول 
names= input("Enter the first and last name of your friends separated by a comma:").split(", ")
two_letters = []

for name in names:
    split_name = name.split(" ") 
    print(split_name)

    letter_1 = split_name[0][0]
    letter_2 = split_name[1][0]
    abbreviation = f"{letter_1}.{letter_2}."
    two_letters.append(abbreviation)


print("Abbreviated Names:")
for x in two_letters:
    print(x)
    
    #المشروع الثاني
    sentence = input("Enter a sentence: ")
word = sentence.split(" ")
reversed_word = word[::-1]
reversed_sentence = " ".join(reversed_word)
print(f"Reversed sentence: {reversed_sentence}")

    
