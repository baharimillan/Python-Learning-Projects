a = input("Enter Your Age: ")

a = int(a)

if a >= 18 and a < 60:
    print("You can Work.")

if a >= 18:
    print("Adult")
    if a < 60:
        print("You can Work.")
