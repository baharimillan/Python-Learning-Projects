myFile = open("Task.txt", "w")

myFile.write("Hello,\nHow are you?")

myFile.close()

myFile = open("Task.txt", "r")

print(myFile.read())

myFile.close()
