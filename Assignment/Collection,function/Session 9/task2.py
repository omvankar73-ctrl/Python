"""Given a list of food item prices from a Zomato order: [120, 250, 99, 180, 310], 
use a lambda function with the map() function to add a 10% service charge to each price and
 print the updated list."""
prices = [120, 250, 99, 180, 310]
updated_prices = list(map(lambda x: x + (x * 0.1), prices))
print(updated_prices)