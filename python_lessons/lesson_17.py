# Deleting a file in python uses import os module
import os
# check if file exists, before deleting it.
if os.path.exists("myfile.txt"):
    os.remove("myfile.txt")
else:
    print("The file does not exist")

#to delete folder use os.rmdir() method
# note that 
