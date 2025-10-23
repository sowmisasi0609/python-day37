inventory = (
    ("Laptop", 70000),
    ("Mouse", 1500),
    ("Keyboard", 2500),
    ("Monitor", 12000)
)

print("📦 Inventory Items:")
for item in inventory:
    print(f"{item[0]} - Rs.{item[1]}")

search_item = input("\nEnter item name to search: ").strip()
found = next((item for item in inventory if item[0].lower() == search_item.lower()), None)

if found:
    print(f"\n✅ {search_item} is available at Rs.{found[1]}")
else:
    print(f"\n❌ {search_item} is not available in the inventory.")

remove_item = input("\nEnter item name to remove: ").strip()
inventory = tuple(item for item in inventory if item[0].lower() != remove_item.lower())

print("\n🧾 Updated Inventory:")
for item in inventory:
    print(f"{item[0]} - Rs.{item[1]}")
