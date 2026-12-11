import random
the_word = ["Adham","Jana","Islam","Qamar"]
random_chose = random.choice(the_word)
# اعرض مسافات بنفس عدد حروف الكلمة
display = []
for letter in random_chose:
# letter = ""
display.append("")
print(display)
#اطلب تخمين حرف
while "_" in display:
guess_char = input("Please guess a letter: ")
# لو صحيح, بدل مسافة بحرف واعرض

for position in range(len(random_chose)):
if random_chose[position] == guess_char:
display[position] = guess_char

print(display)
