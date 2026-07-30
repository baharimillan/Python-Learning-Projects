count = input("Input Line Count: ")
count = int(count)

numbers = range(1, count + 1);

for number in numbers:
    print("*" * number)