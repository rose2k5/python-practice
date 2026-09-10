import json

my_data = {
    "name" : "Rose", "age":20
}
#with open("data.json", "w") as file:
   # json.dump(my_data, file)

with open("data.json", "r") as file:
    loaded_data = json.load(file)
print(loaded_data)
print(loaded_data["name"])