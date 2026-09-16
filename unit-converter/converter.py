print ("=== unit & Currency Converter ===")
print("Version 0.1 - by Rose Ameh")

# request the user to enter a number 
def km_to_miles():
    km = float(input("Enter distance in km: "))
    # converts user value to miles using this formula
    miles = km * 0.621371
    print(f"{km} km is equal to {miles:.2f} miles")
km_to_miles()

def kg_to_lbs():
    kg = float(input("Enter weight in kg: "))
    lbs = kg * 2.20462
    print(f"{kg} kg is equal to {lbs:.2f} lbs")
kg_to_lbs()

def celsius_to_fahrenheit():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = celsius * 9/5 + 32
    print(f"{celsius} °C is equal to {fahrenheit:.2f} °F")
celsius_to_fahrenheit()