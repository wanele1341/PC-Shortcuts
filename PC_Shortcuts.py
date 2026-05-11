import os

def menu():
    
    print ("------------------- MENU -----------------------")

    print("\n")
    print ("1. Shutdown")
    print ("2. Restart")
    print ("3. PC Specs")
    print ("4. PC Settings")
    print ("5. Control Panel")
    print ("6. Exit")
    print("\n")

    print("------------------------------------------------")

    choice = input("Enter your choice :")

    if choice == "1":
        os.system("/s /t 5")
    elif choice == "2":
        os.system("/r /t 5")
    elif choice == "3":
        os.system("systeminfo")
    elif choice == "4":
        os.system("start ms-settings:")
    elif choice == "5":
        os.system("control")
    elif choice == "6":
        print("ALL DONE 👍 XARP XARP!!!")
    return menu()

menu()