a = input("Enter Your Mark: ")

a = int(a)

if a >= 90:
    print("A")
elif a >= 75:
    print("B")
elif a >= 60:
    print("C")
else:
    print("D")

result = "Pass" if a >= 40 else "Fail"

# if a >= 40:
#    result = "Pass"
# else:
#    result = "Fail"

print(result)
