print ("=== unit & Currency Converter ===")
print("Version 0.1 - by Rose Ameh")

# request the user to enter a number 
km = float(input("enter a number: "))
# converts user value to miles using this formula
miles = km * 0.621371
print(f"{km} km is equal to {miles:.2f} miles")