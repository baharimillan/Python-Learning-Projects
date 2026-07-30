menu = 1

while menu != 0:
    print("1 : Add (+)")
    print("2 : Sub (-)")
    print("3 : Mul (*)")
    print("4 : Div (/)")
    print("0 : EXIT")

    menu = int(input("Select an item: "))

    if menu == 1:
        a = int(input("a: "))
        b = int(input("b: "))
        print("Result = ", a + b)
    elif menu == 2:
        a = int(input("a: "))
        b = int(input("b: "))
        print("Result = ", a - b)
    elif menu == 3:
        a = int(input("a: "))
        b = int(input("b: "))
        print("Result = ", a * b)
    elif menu == 4:
        a = int(input("a: "))
        b = int(input("b: "))
        print("Result = ", a / b)