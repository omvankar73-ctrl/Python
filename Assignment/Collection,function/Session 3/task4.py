"""You have two lists: one with Zomato restaurant names ['Burger Hub', 'Pizza Point', 
'Sushi House'] and another with their delivery times in minutes [30, 25, 40]. 
Use the zip() function to pair each restaurant with its delivery time and print each
pair in the format: 'Burger Hub - 30 min'."""

restaurant_names = ['Burger Hub', 'Pizza Point', 'Sushi House']
delivery_times = [30, 25, 40]

for restaurant, time in zip(restaurant_names, delivery_times):
    print(f"{restaurant} - {time} min")