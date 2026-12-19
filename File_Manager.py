filename = 'demo.txt'

def write_entry():
    entry = input("write your journal entry: ")
    with open(filename,'a') as file:
        data = file.write(entry)
        print(data)

def read_all():
    with open(filename,'r') as file:
        print("\nAll File entities are: ")
        print(file.read())

def search():
    keyword = input("Enter the keyword is search: ")
    with open(filename,'r') as file:
        all_lines = file.readlines()
        for line in all_lines:
            if keyword.lower() in line.lower():
                print(line.strip())

        print("\n Matching Entities:")

while True:
    print("\n-----File Journal Menu------")
    print("1. Add Entry")
    print("2. Read All Entities")
    print("3. Search Entities")
    print("4. Exit")

    choice = int(input("Enter the choice(1-4):"))
    if choice == 1:
        write_entry()

    elif choice == 2:
        read_all()

    elif choice == 3:
        search()

    elif choice == 4:
        break

    else:
        print("\n---Invalid Choice----")