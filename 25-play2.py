import random
round =0
wins = 0
lose = 0
drews = 0
while round<3:
    round+=1
    print(f"round: {round}")
    computer = ["rock", "paper", "scissors"]
    computer = random.choice(computer)
    player = input("enter =rock , paper , scissors:  ")
    print("computer :", computer)

    if player == computer:
        print("drews")
        drews += 1
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("you win")
        wins += 1
    else:
        print("you lose")
        lose += 1

print(f"lose : {lose}\nwins : {wins}\ndrews : {drews}")
if wins>=2 :
    print ("you wins round")
else :
    print("you lose")    