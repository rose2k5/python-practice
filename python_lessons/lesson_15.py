#Python file write
# To write to file add a parameter to the open() function
# "a"- append - will add to the end of the file
# "w" - Write overite any existing content

with open("openfile.txt", "a") as file2:
    file2.write("\n- We also render online streamless Digital classes")
   
# open and read the file after the appendind:
with open("openfile.txt") as file2:
    print(file2.read())
    