print("============================")
print("  Welcome to Ride Builder!  ")
print("============================")

print("Step 1: Pick your vehicle")
print("  1 - Bike")
print("  2 - Car")
print()

try:
    choice = int(input("Enter your choice (1 or 2): "))
    print()

    if choice == 1:
        print("Step 2: Pick your bike type")
        print("  1 - Scooter")
        print("  2 - Mountain Bike")
        print()

        bike_type = int(input("Enter your choice (1 or 2): "))
        print()

        if bike_type == 1:
            print("You picked: Scooter!")
            print("Speed     : 15 mph")
            print("Best for  : Short trips and city commuting")
        elif bike_type == 2:
            print("You picked: Mountain Bike!")
            print("Speed     : 20 mph")
            print("Best for  : Off-road trails and rugged terrain")
        else:
            print("Invalid choice. Please restart the program and select a valid option.")
    elif choice == 2:
        print("Step 2: Pick your car type")
        print("  1 - Sedan")
        print("  2 - SUV")
        print()

        car_type = int(input("Enter your choice (1 or 2): "))
        print()

        if car_type == 1:
            print("You picked: Sedan!")
            print("Speed     : 120 mph")
            print("Best for  : Comfortable city and highway driving")
        elif car_type == 2:
            print("You picked: SUV!")
            print("Speed     : 110 mph")
            print("Best for  : Family trips and off-road adventures")
        else:
            print("Invalid choice. Please restart the program and select a valid option.")
    else:
        print("Invalid choice. Please restart the program and select a valid option.")
except ValueError:
    print("\nInvalid input. Please enter a number (1 or 2).")