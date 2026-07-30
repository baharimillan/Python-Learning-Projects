import random

password = random.randint(1000, 9999)
count = 0
while True:
    user = int(input("enter your password: "))
    count += 1
    if user == password:
        print("unlocked")
        break
    elif count < 3:
        print("try again")
    else:
        print("invalid password")
        break
