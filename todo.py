import os

todo = []

def Clear():
    os.system("cls")

def menu():
    print("1 = Add Task")
    print("2 = Remove Task")
    print("3 = Show Tasks")
    print("4 = Save Tasks")
    print("5 = Exit")
    user = int(input("Enter your choice: "))
    return user

def Add():
    item = input("Enter Task: ")
    todo.append(item)

def Remove():
    i = int(input("enter number to remove: "))
    todo.pop(i-1)
    Show()

def Show():
    i = 1
    for item in todo:
        print(i, ".", item)
        i += 1
    print("-" * 50)

def Save():
    myFile = open("Task.txt", "w")
    for item in todo:
        myFile.write(item + "\n")
    myFile.close()

def Load():
    myFile = open("Task.txt", "r")
    for item in myFile:
        todo.append(item.strip())
    myFile.close()

Load()
Clear()
while True:
    choice = menu()
    if choice == 1:
        Clear()
        Add()
        Clear()
    elif choice == 2:
        Clear()
        Show()
        Remove()
    elif choice == 3:
        Clear()
        Show()
    elif choice == 4:
        Clear()
        Save()
    elif choice == 5:
        break
    else:
        print("invalid choice")
