"""Given two lists — one of product names and one of their prices — use the zip() function to create a dictionary mapping each product to its price, then print the dictionary."""
product_names = ["Apple", "Banana", "Orange"]
prices = [1.20, 0.80, 1.50]

product_dict = dict(zip(product_names, prices))
print(product_dict)
