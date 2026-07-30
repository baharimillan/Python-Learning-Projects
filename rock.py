import random
from MyFunctions import ai_print

def print_menu():
    ai_print("1 = rock")
    ai_print("2 = paper")
    ai_print("3 = scissors")
    ai_print("4 = exit")


def user_choice():
    user = int(input("choice: "))
    if user > 4:
        ai_print("invalid choice")
        print_menu()
        user_choice()
    else:
        return user


def com_choice():
    com = random.randint(1, 3)

    if com == 1:
        ai_print("Computer Chioce: 🪨\tRock")
    elif com == 2:
        ai_print("Computer Chioce: 📄\tPaper")
    else:
        ai_print("Computer Chioce: ✂️\tScissors")

    return com


def check_logic(user, com):
    if com == user:
        ai_print("draw")
    elif (
        (user == 1 and com == 3) or (user == 2 and com == 1) or (user == 3 and com == 2)
    ):
        ai_print("you win")
    else:
        ai_print("you lose")


def score():
    pass


count = 1
while count < 6:
    print_menu()
    user = user_choice()
    if user == 4:
        break
    com = com_choice()
    check_logic(user, com)
    count += 1
