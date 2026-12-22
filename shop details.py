from collections import deque

# Hash Map
products = {}

# Set
product_codes = set()

# Queue
orders = deque()

# Stack
view_history = []

# Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def display(self):
        temp = self.head
        print("Product Linked List:")

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


product_list = LinkedList()


# Tree
category_tree = {
    "Grocery": {
        "Drinks": {
            "Milk": {},
            "Juice": {}
        },
        "Food": {
            "Rice": {},
            "Wheat": {}
        },
        "Snacks": {
            "Biscuits": {},
            "Chips": {}
        }
    }
}


def display_tree(tree, level=0):
    for key, value in tree.items():
        print("  " * level + key)
        display_tree(value, level + 1)


# Add Product
def add_product():
    code = input("Enter product code: ")

    if code in product_codes:
        print("Duplicate product code not allowed!")
        return

    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    products[code] = {
        "name": name,
        "quantity": quantity
    }

    product_codes.add(code)
    product_list.add(name)

    print("Product added successfully!")


# Search Product
def search_product():
    code = input("Enter product code to search: ")

    if code in products:
        print("Product Found!")
        print("Name:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])

        view_history.append(code)
    else:
        print("Product not found!")


# Add Order
def add_order():
    code = input("Enter product code: ")

    if code not in products:
        print("Product not found!")
        return

    quantity = int(input("Enter order quantity: "))

    orders.append((code, quantity))

    print("Order added to queue!")


# Process Order
def process_order():
    if not orders:
        print("No orders available!")
        return

    code, quantity = orders.popleft()

    if products[code]["quantity"] >= quantity:
        products[code]["quantity"] -= quantity

        print("Order processed successfully!")
        print("Product:", products[code]["name"])
        print("Remaining Stock:", products[code]["quantity"])
    else:
        print("Insufficient stock! Order cannot be processed.")


# Previous Product
def previous_product():
    if len(view_history) <= 1:
        print("No previous product available!")
        return

    view_history.pop()
    code = view_history[-1]

    print("Previous Product:")
    print("Name:", products[code]["name"])
    print("Quantity:", products[code]["quantity"])


# Main Menu
while True:

    print("\n===== GROCERY SHOP MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Add Customer Order")
    print("4. Process Order")
    print("5. Previous Viewed Product")
    print("6. Display Linked List")
    print("7. Display Category Tree")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        search_product()

    elif choice == "3":
        add_order()

    elif choice == "4":
        process_order()

    elif choice == "5":
        previous_product()

    elif choice == "6":
        product_list.display()

    elif choice == "7":
        print("\nGrocery Category Tree:")
        display_tree(category_tree)

    elif choice == "8":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Please try again.")