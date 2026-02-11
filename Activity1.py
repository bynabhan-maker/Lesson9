med = input("Do you have a medical cause (Y or N):")
att = int(input("Enter your attendance:"))

if med =="Y":
    print("You are allowed.")
else:
    if att >= 75:
        print("You are allowed.")
    else:
        print("You are not allowed.")