# this function converts temperature from fahrenheit to celsius
def fahrenheit_to_celsius(fahrenheit):
    return(fahrenheit-32) * 5/9
print(fahrenheit_to_celsius(77))

# Assigne default parameters values
def my_function(name = "friend"):
    print("Hello", name)

my_function("Mary")
my_function()

#keywords arguments function uses key = value syntax
def my_function(animal, name):
    print("I have an animal")
    print("My", animal + "'s name is", name)
my_function(animal = "dog", name = "Buddy") #key = value syntax

# e.g positional argument
def my_function(animal, name):
    print("I have an animal")
    print("My", animal + "'s name is", name)
my_function("dog", "buddy")

#e.g of mixing positional and keyword arguments function
def my_function(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5) # postional arguments was comes first

 # Passing differnt data types(string, number, list, dictionary e.tc) as argurment to function
 #sending list as argument to a function
def my_function(person):
    print("Name", person["name"])
    print("Age", person["age"])
my_person = {"name": "Emil", "age":"20"}
my_function(my_person)

# e.g of when function returns a value using "return" statement
def my_function(a, b):
    return a ** b #operator for raising powers
result = my_function(3, 6)
print(result)

# e.g of when a function returns a list
def my_function():
    return["apple", "bannana", "cherry"]
fruits = my_function()
print(fruits[0])
print(fruits[1])
print(fruits[2])

# e.g of a function that returns a turple
def my_function():
    return(10, 20)
x, y = my_function()
print("x:", x)
print("y:", y)

# this function is an example of combining positional- only and keyword-only
# arguments before '/' are positional while arguments after * are keyword only
def my_function(a, b, /, *, c,d):
    return a + b + c + d
result = my_function(5, 10, c = 15, d = 5)
print(result)
# note
# if you do not know the number of argument that will passed use * while for keyword arguments use **

