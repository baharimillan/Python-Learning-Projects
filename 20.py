while True:
    num = int(input("enter your number: "))
    for i in range(1, 11):
        print(num, "*", i, "=", num * i)

    userChoice = input("Do you want continue (y)? ")
    if userChoice != "y":
        break