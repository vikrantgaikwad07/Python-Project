from book_manager import *

def show_menu():
    while True:
        print("===Library Management System===")
        print("1. Add Books")
        print("2. View Books")
        print("3. Search Books")
        print("4. Delete Books")
        print("5. Exit")
        choice = int(input("Enter the choice(1-5): "))

        if choice == 1:
            add_book()

        elif choice == 2:
            view_books()

        elif choice == 3:
            search_books()

        elif choice == 4:
            delete_books()

        elif choice == 5:
            break

        else:
            print("---Invalid Choice---")
            input("\nPress Enter to Continue")

if __name__ == "__main__":
    show_menu()