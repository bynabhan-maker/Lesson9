print("Select your ride:")
print("1. Bike")
print("2. Car")
choice = int(input("Enter your choice(1 for bike, 2 for car):"))

if (choice == 1):
    print("What type of bike?")
    print("1. Electric bike")
    print("2. Dirt bike")

    choice2 = int(input("Enter your choice for a bike:"))
    if choice2 == 1:
        print("You have selected an electric bike.")
    else:
        print("You have selected a dirt bike.")

elif (choice  == 2):
    print("What type of car?")
    print("1. Electric car")
    print("2. Supercar")

    choice3 = int(input("Enter your choice for a car:"))
    if choice3 == 1:
        print("You have selected an electric car.")
    else:
        print("You have selected a supercar.")
    
else:
    print("Wrong Choice.")   