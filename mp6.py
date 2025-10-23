cart = []
def add_product(name, price):
    cart.append([name, price])
    print(f"✅ Product '{name}' added successfully at Rs.{price}!")

def remove_product(name):
    for item in cart:
        if item[0].lower() == name.lower():
            cart.remove(item)
            print(f"🗑️ Product '{name}' removed successfully!")
            return
    print("⚠️ Product not found in the cart!")

def view_cart():
    if not cart:
        print("🛒 Your cart is empty!")
    else:
        print("\n🛍️ Shopping Cart:")
        for index, item in enumerate(cart, start=1):
            print(f"{index}. {item[0]} - Rs.{item[1]}")
        total_price = sum(item[1] for item in cart)
        print(f"\n🧾 Total Items: {len(cart)}")
        print(f"💰 Total Price: Rs.{total_price}")

def checkout():
    if not cart:
        print("🛒 Your cart is empty! Add items before checkout.")
    else:
        total_price = sum(item[1] for item in cart)
        print("\n✅ Checkout Summary:")
        for item in cart:
            print(f"- {item[0]}: Rs.{item[1]}")
        print(f"\n💵 Grand Total: Rs.{total_price}")
        print("🎉 Thank you for shopping with us!")
        cart.clear()  # Empty the cart after checkout

while True:
    print("\n========== SHOPPING CART SYSTEM ==========")
    print("1 Add Product")
    print("2 Remove Product")
    print("3 View Cart")
    print("4 Checkout")
    print("5 Exit")
    print("==========================================")

    try:
        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
            name = input("Enter Product Name: ").strip()
            try:
                price = float(input("Enter Price: "))
                add_product(name, price)
            except ValueError:
                print("⚠️ Please enter a valid price!")

        elif choice == 2:
            name = input("Enter Product Name to Remove: ").strip()
            remove_product(name)

        elif choice == 3:
            view_cart()

        elif choice == 4:
            checkout()

        elif choice == 5:
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please enter a number between 1 and 5.")

    except ValueError:
        print("⚠️ Please enter a valid number!")
