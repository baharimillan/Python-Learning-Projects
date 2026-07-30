import random

computer = random.randint(1, 100)
count = 0
while count < 7:
    player = int(input("enter your guess:\t "))
    count += 1

    if computer > player:
        print("bigger")
    elif computer < player:
        print("smaller")
    else:
        print("number is: ", computer, "you win")
        break
    if count == 7 and player != computer:
        print("number is: ", computer, "you lose")
