# Exercise on loop
numbers = [0, 1, 2, 3, 4]
total = sum(numbers)
print(total)
for number in numbers:
    if number %2 == 0:
        print(number, "is an even number")
    elif number %2 != 0:
        print(number, "is an odd number")

figures = [10, 15, 22, 7, 33, 40]
for figure in figures:
    if figure > 20 :
        print(figure, "is greater 20")
