def Add(a, b):
    z = a + b
    return z

def Subtract(a, b):
    return a - b

def Multiply(a, b):
    return a * b

def Divid(a, b):
    return a / b

def DisplayMenu():
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divid")
    choice = int(input("Choice menu:"))
    return choice

def InputNumber(message):
    x = int(input(f"Enter {message}: "))
    return x

def DisplayResult(result):
    print(f"Result : {result}")

def DoOperation(menu, x, y):
    if menu == 1:
        result = Add(x, y)
        DisplayResult(result)
    elif menu == 2:
        result = Subtract(x, y)
        DisplayResult(result)
    elif menu == 3:
        result = Multiply(x, y)
        DisplayResult(result)
    elif menu == 4:
        result = Divid(x, y)
        DisplayResult(result)
    else:
        print("Invalid Choice!")

while True:
    menu = DisplayMenu()

    x = InputNumber("a: ")
    y = InputNumber("b: ")

    DoOperation(menu, x, y)