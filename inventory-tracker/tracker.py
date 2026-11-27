inventory = [
    {"item":"Notebook", "price": 5, "quantity": 20},
    {"item":"Ruler", "price": 2.5, "quantity":35},
    {"item":"Pen", "price":50, "quantity": 40},
]
sales = []
def view_inventory():
    for item in inventory:
        print(f"{item['item']}, {item['price']:.2f}, {item['quantity']}")
        
def add_item():
    item = input("Add an item name: ")
    price = float(input("Add a price: "))
    quantity = int(input("Enter the quantity: "))
    new_item = {"item":item,"price":price,"quantity":quantity}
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

def update_item():
    wanted = input("Enter the item you want to update: ")
    for item in inventory:
        if item["item"].lower() == wanted.lower():
            print("1. price")
            print("2. quantity")
            field = input("Select 1 or 2: ")
            if field == "1":
                new_price = float(input("Enter the new price: "))
                item["price"] = new_price
            elif field == "2":
                quantity = int(input("Enter the new quantity: "))
                item["quantity"] = quantity
            else:
                print("Invalid choice")
            return
    print("not found! add item")
def sell_item():
    wanted = input("Enter the item you want to sell: ")
    for item in inventory:
        if item["item"].lower() == wanted.lower():
            amount = int(input("How many do you want to sell: "))
            if amount > item["quantity"]:
                print("Not enough stock")
                return
            item["quantity"] -= amount
            sale_card = {"item":item["item"],
                         "amount":amount,
                         "total":item["price"] * amount,
            }
            sales.append(sale_card)
            print("Sold!")
            return
    print("Item not found")
# Add sales report with total revenue
def view_sales():
    if not sales:
        print("No sales yet")
        return

    revenue = 0
    for sale in sales:
        print(f"{sale['item']}, {sale['amount']}, {sale['total']:.2f}")
        revenue += sale["total"]

    print(f"Total revenue: {revenue:.2f}")
while True:
    print("=======================================================================")
    print("A SIMPLE INVENTORY TRACKER SYSTEM")
    print("=======================================================================")
    print("1. View inventory")
    print("2. Add item")
    print("3. Search Item")
    print("4. Update Item")
    print("5. Sell Item")
    print("6. View Sales")
    print("7. Quit")

    choice = input("Select one option: ")
    if choice == "1":
        view_inventory()
    elif choice == "2":
        add_item()
    elif choice == "3":
        search_item()
    elif choice == "4":
        update_item()
    elif choice == "5":
        sell_item()
    elif choice =="6":
        view_sales()
    elif choice =="7":
        break
    else:
        print("Invalid option")

