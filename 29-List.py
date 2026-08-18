students = []

while True:
    user_name = input("pls enter your name:")
    if user_name == "0":
        break
    students.append(user_name)

i = 1
for student in students:
    print(i, ".", student)
    i += 1

i = int(input("pls enter number to remove: "))

students.pop(1 - 1)
students.remove(i)

for x in students:
    print(x)

i = 0
while i < len(students):
    x = students[i]
    print(x)
    i += 1