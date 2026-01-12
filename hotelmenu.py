menu = {
    "pizza": 99,
    "pasta": 79,
    "salad": 49,
    "burger": 89,

}

print("welcome to my python restaurant")
print("pizza:99\npasta:79\nsalad:49\nburger:89")

order_total = 0

item_1 = input("Enter the name of order you want to order =").strip().lower()
if item_1 in menu :
    order_total += menu[item_1]
    print(f"{item_1} added to your order.")
else:
    print(f"sorry, ordered item {item_1} is not available yet.")

another_order = input("do you want to order another item? (yes/no) =").strip().lower()
if another_order == "yes":
    item_2 = input("Enter the name of order you want to order =").strip().lower()
    if item_2 in menu :
        order_total += menu[item_2]
        print(f"{item_2} added to your order.")
    else:
        print(f"sorry, ordered item {item_2} is not available yet.")

print(f"the total amount of order to pay is : {order_total}")
