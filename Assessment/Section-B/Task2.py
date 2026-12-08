import random
# Restaurant Menu (Nested Dictionary)
menu = {
    "Paneer Tikka": {"price": 180, "category": "Starter"},
    "Veg Manchurian": {"price": 150, "category": "Starter"},
    "Paneer Butter Masala": {"price": 280, "category": "Main"},
    "Veg Biryani": {"price": 220, "category": "Main"},
    "Gulab Jamun": {"price": 80, "category": "Dessert"},
    "Ice Cream": {"price": 100, "category": "Dessert"}
}
# Display Menu
print("========== RESTAURANT MENU ==========")
for item, details in menu.items():
    print(item, "- Rs.", details["price"], "-", details["category"])
# Take Budget From User
budget = int(input("\nEnter your budget: "))
# List Comprehension (Budget Picks)
budget_picks = [
    item for item, details in menu.items()
    if details["price"] < budget
]
print("\n========== BUDGET PICKS ==========")
if budget_picks:
    for item in budget_picks:
        print(item, "- Rs.", menu[item]["price"])
else:
    print("No items available within your budget.")
# Chef's Pick of the Day
chef_pick = random.choice(list(menu.keys()))
print("\n========== CHEF'S PICK OF THE DAY ==========")
print(chef_pick, "- Rs.", menu[chef_pick]["price"])
# Group Items By Category
categories = {}
for item, details in menu.items():
    category = details["category"]
    if category not in categories:
        categories[category] = []
    categories[category].append(item)
# Display Category And Average Price
print("\n========== CATEGORY WISE MENU ==========")
for category, items in categories.items():
    total = 0
    print("\nCategory:", category)
    for item in items:
        price = menu[item]["price"]
        print(item, "- Rs.", price)
        total = total + price
    average = total / len(items)
    print("Average Price: Rs.", round(average, 2))
print("\nThank you!")
