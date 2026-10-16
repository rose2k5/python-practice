inventory = [
    {"item":"Notebook", "price": 5, "quantity": 20},
    {"item":"Ruler", "price": 2.5, "quantity":35},
    {"item":"Pen", "price":50, "quantity": 40},
]
def view_inventory():
    for item in inventory:
        print(f"The {item['item']} cost {item['price']:.2f} for {item['quantity']}")


def add_item():
    item = input("Add an item name: ")
    price = float(input("Add a price: "))
    quantity = int(input("Enter the quantity: "))
    new_item = {"item":item,"price": price, "quantity":quantity}
    inventory.append(new_item)

def search_item():
    print("---------------------------------------------------------------------")
    wanted = input("Enter the name of the item: ")
    for item in inventory:
        if item["item"].lower() == wanted.lower():
            print("----------------------------------------------------------------------")
            print(f"{item['item']}, {item['price']:.2f}, {item['quantity']}")
            return
    print("Item not found! add new item.")

while True:
    print("=======================================================================")
    print("A SIMPLE INVENTORY TRACKER SYSTEM")
    print("=======================================================================")
    print("1. View inventory")
    print("2. Add item")
    print("3. Search Item")
    print("4. Quit")
    
    choice = input("Select one option: ")
    if choice == "1":
        view_inventory()
    elif choice == "2":
        add_item()
    elif choice == "3":
        search_item()
    elif choice == "4":
        break
    else:
        print("Invalid option")

    