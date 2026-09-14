file = open("demofile.txt")
print(file.read())
file.close()

# use with open if you dont want to close the file
# use the readline() function to read the lines
# to read two lines, you have to call the realine function twice.

with open("openfile.txt") as file2:
    for readfile in file2:
     print(readfile)
