"""simulate a Zomato-style restaurant menu using a nested dictionary: each restaurant name as a key, and 
its value as another dictionary with keys 'cuisine' and 'rating'. Add two restaurants, then update the 
rating of one restaurant to a new value.<br><br><em><strong>Hint:</strong> Use dictionary indexing to 
access and update the nested 'rating' value.</em>"""

restaurants = {
    "Spice Garden": {
        "cuisine": "Indian",
        "rating": 4.2
    },
    "Pizza Hub": {
        "cuisine": "Italian",
        "rating": 4.0
    }
}

restaurants["Pizza Hub"]["rating"] = 4.5
print(restaurants)