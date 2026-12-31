
import time

print("===== TRAFFIC SIGNAL MANAGEMENT SYSTEM =====")

while True:
    print("\n1. Red Light")
    print("2. Yellow Light")
    print("3. Green Light")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("RED LIGHT - STOP")
        time.sleep(2)

    elif choice == "2":
        print("YELLOW LIGHT - WAIT")
        time.sleep(2)

    elif choice == "3":
        print("GREEN LIGHT - GO")
        time.sleep(2)

    elif choice == "4":
        print("Traffic System Closed")
        break

    else:
        print("Invalid Choice! Try Again.")
