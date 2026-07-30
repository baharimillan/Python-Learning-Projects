import random
player = input("enter your choice: ").lower()
choiece = ["rock", "paper", "scissors"]
computer = random.choice(choiece)
print("computer choicec", computer)
if player == computer:
    print("mosavy")
elif (player=="rock" and computer=="scissors") or (player=="paper" and computer=="rock") or (player=="scissors" and computer=="paper"):
    print("you wine")
elif player in choiece:
    print("computer wine")
else :
    print("invalid inpute")






