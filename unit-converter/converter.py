print ("=== unit & Currency Converter ===")
print("Version 0.1 - by Rose Ameh")

# Converts a distance from kilometers to miles
def km_to_miles():
    km = float(input("Enter distance in km: "))
    # converts user value to miles using this formula
    miles = km * 0.621371
    print(f"{km} km is equal to {miles:.2f} miles")

# Converts a weight from kg to lbs
def kg_to_lbs():
    kg = float(input("Enter weight in kg: "))
    lbs = kg * 2.20462
    print(f"{kg} kg is equal to {lbs:.2f} lbs")
# Converts temperature from celsius to fahrenheit 
def celsius_to_fahrenheit():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius * 9/5 + 32
    print(f"{celsius} °C is equal to {fahrenheit:.2f} °F")


menu = """Select an operation:
1. Km to Miles
2. Kg to Lbs
3. Celsius to Fahrenheit
4. Quit
"""
# continue to loop until user enters quit
while True:
    print(menu)
    operation = input("Select an operation or enter 4 to quit: ") 
# conditional statement to check the user selection
    if operation == "1":
        km_to_miles()
    elif operation == "2":
        kg_to_lbs()
    elif operation == "3":
        celsius_to_fahrenheit()
    elif operation == "4":
        print("See you next time!")
        break
    else:
        print("Invalid operation")