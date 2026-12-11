"""Your manager asks you to display only items priced above Rs 150, count them, and
calculate their subtotal — all in a single pass through the list. Compare using a for loop directly
on the list versus slicing the list first. Which approach is more memory-efficient for a cart of 200
items, and why?"""

cart = [
    ("Pizza", 250),
    ("Burger", 120),
    ("Sandwich", 180),
    ("Pasta", 200),
    ("Coffee", 100),
    ("Paneer Tikka", 220)
]
count=0
subtotal=0
for item,price in cart:
    if price > 150:
        count += 1
        subtotal += price
print(f"Count of items priced above Rs 150: {count}")
print(f"Subtotal of items priced above Rs 150: {subtotal}")


#using slicing
count_slice=0
subtotal_slice=0
for item, price in cart[0:]:
    if price > 150:
        count_slice += 1
        subtotal_slice += price
print(f"Count of items priced above Rs 150 (using slicing): {count_slice}")
print(f"Subtotal of items priced above Rs 150 (using slicing): {subtotal_slice}")