# this copy content from an old file to a new file
with open("openfile.txt", "r") as source:
    content = source.read()

# Write into a new file
with open("newfile.txt", "w") as destination:
    destination.write(content)

# Read the new file
with open("newfile.txt", "r") as file:
    print(file.read())

# x - create a new file called "myfile.txt":
f = open("myfile.txt", "x")
    