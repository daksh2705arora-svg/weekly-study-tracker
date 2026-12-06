
# Weekly Study Time Tracker

def show_menu():
    print("\n===== WEEKLY STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Study Summary")
    print("4. Display Charts")
    print("5. Exit")


def add_session():
    print("Add Study Session feature will be available soon.")


def view_sessions():
    print("View Saved Sessions feature will be available soon.")


def show_summary():
    print("Study Summary feature will be available soon.")


def display_charts():
    print("Charts feature will be available soon.")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
