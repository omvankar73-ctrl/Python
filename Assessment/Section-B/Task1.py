# Food Menu (List of Tuples)
menu = [
    ("Pizza", 250),
    ("Burger", 120),
    ("Pasta", 180),
    ("Sandwich", 100),
    ("French Fries", 80),
    ("Cold Coffee", 90)
]
# Display Menu
print("========== FOOD MENU ==========")
for i in range(len(menu)):
    print(i + 1, ".", menu[i][0], "- Rs.", menu[i][1])

# Empty Cart
cart = []
# Taking User Input
while True:
    choice = input("\nEnter item number to add to cart (or 'done' to finish): ")

    if choice.lower() == "done":
        break

    if choice.isdigit():
        choice = int(choice)

        if choice >= 1 and choice <= len(menu):
            cart.append(menu[choice - 1])
            print(menu[choice - 1][0], "added to cart!")
        else:
            print("Invalid item number!")

    else:
        print("Please enter a valid number or 'done'.")


# Function to Calculate Total
def calculate_total(cart):
    total = 0

    for item in cart:
        total = total + item[1]

    return total


# Calculate Bill
base_total = calculate_total(cart)

# Apply GST
if base_total > 600:
    gst_rate = 18
elif base_total > 300:
    gst_rate = 5
else:
    gst_rate = 0

gst_amount = base_total * gst_rate / 100

final_amount = base_total + gst_amount


# Print Order Summary
print("\n========== ORDER SUMMARY ==========")

if len(cart) == 0:
    print("Your cart is empty!")

else:
    for item in cart:
        print(item[0], " - Rs.", item[1])
    print("-----------------------------------")
    print("Base Total      : Rs.", base_total)
    print("GST Rate        :", gst_rate, "%")
    print("GST Amount      : Rs.", gst_amount)
    print("-----------------------------------")
    print("Final Payable   : Rs.", final_amount)

print("===================================")
print("Thank you for ordering!")
