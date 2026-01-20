# Menu-Based Personal Introduction Program
# Author: Student
# Description: Collects user details and displays a friendly welcome message

def collect_user_info():
    name = input("What is your name? ")
    age = input("How old are you? ")
    hobby = input("What is your favorite hobby? ")
    city = input("Which city are you from? ")

    print("\n--- Welcome Message ---")
    print(f"Welcome {name}! 😊")
    print(f"You are {age} years old and love {hobby}.")
    print(f"It's great to meet someone from {city}!")
    print("Hope you have a fantastic day! 🌟\n")

def show_menu():
    print("===== Personal Introduction Menu =====")
    print("1. Enter Personal Details")
    print("2. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-2): ")

    if choice == "1":
        collect_user_info()
    elif choice == "2":
        print("Thank you for using the program. Goodbye! 👋")
        break
    else:
        print("Invalid choice. Please try again.\n")
