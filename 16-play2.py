import random

while True:
    print("1 -> 🪨\tRock")
    print("2 -> 📄\tPaper")
    print("3 -> ✂️\tScissors")
    print("4 -> Exit")

    userChoice = input("Please Choice: ")
    userChoice = int(userChoice)

    if userChoice > 4:
        print("Invalid Choice")
        continue
    elif userChoice == 4:
        break

    computerChoice = random.randint(1, 3)

    if computerChoice == 1:
        print("Computer Chioce: 🪨\tRock")
    elif computerChoice == 2:
        print("Computer Chioce: 📄\tPaper")
    else:
        print("Computer Chioce: ✂️\tScissors")

    if userChoice == computerChoice:
        print("Drew!")
    elif (
        (userChoice == 1 and computerChoice == 3) or
        (userChoice == 2 and computerChoice == 1) or
        (userChoice == 3 and computerChoice == 2)):
        print("🎉\tYou Win!")
    elif ((computerChoice == 1 and userChoice == 3) or
        (computerChoice == 2 and userChoice == 1) or
        (computerChoice == 3 and userChoice == 2)):
        print("🤖\tComputer Win!")
    print("-" * 30)

print("Good Luck!")