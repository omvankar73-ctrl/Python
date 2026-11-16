"""Build a function update_cart(cart, item, qty) that adds a new item to a Flipkart-style
 cart dictionary or updates the quantity if the item already exists, then returns the updated 
 cart.<br><br><em><strong>Hint:</strong> Use the dictionary's update() method or direct assignment
 for adding/updating entries.</em>"""

def update_cart(cart, item, qty):
    cart[item] = qty
    return cart
def update_cart(cart, item, qty):
    cart.update({item: qty})
    return cart
my_cart = {
    "Laptop": 1,
    "Shoes": 2
}
print(update_cart(my_cart, "Mobile", 1))
print(update_cart(my_cart, "Shoes", 3))

