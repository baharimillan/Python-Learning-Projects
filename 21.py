num = int(input("enter your number:\t"))

isPrime = True

for i in range(2, num):
    if num % i == 0:
        isPrime = False
        break

if isPrime:
    print("Is Prime")
else:
    print("not prime")
