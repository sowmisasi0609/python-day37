cart = ("Laptop", "Mouse", "Keyboard", "Monitor", "Mouse")

def show_cart():
    if not cart:
        print(" Your cart is empty!")
    else:
        print("\nShopping Cart Items:")
        for index, item in enumerate(cart, start=1):
            print(f"{index}. {item}")

while True:
    print("\n========== SHOPPING CART SYSTEM ==========")
    print("1 View All Products")
    print("2 Add Product")
    print("3 Remove Product")
    print("4 Count Product Occurrences")
    print("5 Show First Three Products")
    print("6 Exit")
    print("==========================================")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        show_cart()

    elif choice == "2":
        new_item = input("Enter product name to add: ").strip()
        temp_list = list(cart)
        temp_list.append(new_item)
        cart = tuple(temp_list)
        print(f" '{new_item}' added to the cart!")

    elif choice == "3":
        remove_item = input("Enter product name to remove: ").strip()
        if remove_item in cart:
            temp_list = list(cart)
            temp_list.remove(remove_item)
            cart = tuple(temp_list)
            print(f" '{remove_item}' removed from the cart!")
        else:
            print("⚠️ Product not found in the cart!")

    elif choice == "4":
        search_item = input("Enter product name to count: ").strip()
        count = cart.count(search_item)
        print(f"🔢 '{search_item}' appears {count} time(s) in the cart.")

    elif choice == "5":
        print("\n First Three Products in Cart:")
        print(cart[:3])

    elif choice == "6":
        print("👋 Exiting program... Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please enter a number between 1 and 6.")
