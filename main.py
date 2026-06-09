# Car Rental System

cars = {
    "toyota": 5,
    "bmw": 3,
    "tesla": 2
}

rate = 50

while True:
    print("\nCAR RENTAL SYSTEM")
    print("Toyota - 5 available")
    print("BMW - 3 available")
    print("Tesla - 2 available")
    print("4 - Exit")

    choice = input("Select car: ").lower()

    if choice in cars:
        if cars[choice] > 0:
            days = int(input("How many days? "))
            cost = days * rate
            cars[choice] -= 1
            print("Car rented! Cost: $", cost)
        else:
            print("Not available!")

    elif choice == "4":
        break
    else:
        print("Invalid option!")
