total_seconds = input("Please type the number of seconds:")
 
int_seconds = int(total_seconds)
hours = int_seconds // 3600
minutes = (int_seconds % 3600) // 60
seconds = int_seconds % 60

print("This course is: "+str(hours)+" hours and "+str(minutes)+" minutes and "+str(seconds)+" seconds long")
