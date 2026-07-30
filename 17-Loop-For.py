fruits = ["Apple", "Orange", "Banana", "Kivy"]

for fruit in fruits:
    print(fruit)
    print('****')

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for number in numbers:
#     print(number)

numbers = range(10) # numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for number in numbers:
    print(number)
print('-' * 10)

numbers = range(5, 11)
for number in numbers:
    print(number)
print('-' * 10)

numbers = range(1, 11, 2)
for number in numbers:
    print(number)
print('-' * 10)

for number in range(1, 11, 2):
    print(number)
print('-' * 10)

i = 1
while i < 11:
    print(i)
    i += 2