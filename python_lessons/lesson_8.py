# Definie a list of set
names = ["Precious", "Peter", "Patience", "Phlip"]
print(names[0])
# add new element to a set
names.append("Paul")
names.sort()
print(names)

# Create an empty set
s = set()
# Add elements to set
s.add(1)
s.add(2)
s.add(3)
s.add(4)
s.add(3)
print(s)
# remove an element from a set
s.remove(1)
print(s)
print(f"The set has {len(s)}element")

# Tuple
coordinateX = 10.0
coordinateY = 20.0
coordinates = (10.0, 20.0)
print(coordinates)