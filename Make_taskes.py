Done_tasks = []
Ongoing_tasks = []

tasks_list = input("Enter your tasks for today separated by a comma: ").split(", ")

for task in tasks_list:
    print(f"\n{task}\n")
    done = input(f"Did you finish {task} alredy?\n").lower()
    if done == "yes":
        print("Nice Job")
        Done_tasks.append(task)
    else:
        print("Try not to put it off")
        Ongoing_tasks.append(task)
    print("---------")

see_progress = input("Do You want to see your Today's progress? (Yes, No) ").lower()
if see_progress == 'yes':
    print(f"""
    ********* Done Tasks ****\n
{Done_tasks}\n
    ********* Ongoing Tasks ****\n
{Ongoing_tasks}""")

else:
    input("Please hit Enter to exit ...")
