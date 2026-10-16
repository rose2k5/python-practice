inventory = [
    {"name":"Notebook", "price": 5, "quantity": 20},
    {"name":"Ruler", "price": 2.5, "quantity":35},
    {"name":"Pen", "price":50, "quantity": 40},
]
for item in inventory:
    print(f"The {item['name']} cost {item['price']:.2f} for {item['quantity']}")