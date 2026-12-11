"""A new requirement asks for a single-line expression that produces a flat list of all
dishes sold by restaurants in Mumbai. How would you use list comprehension with a nested
dictionary to achieve this? Explain why this is preferred over writing nested for loops when you
need to pass the result directly into another function.
"""

sales={"Mumbai":{"pizza":150,"burger":250,"pasta":60},
       "Ahmedabad":{"Dhokla":100,"khakhra":70},
       "Mumbai_central":{"Sandwich":90,"coffee":40}
       }
dishes=[dish for restaurant,menu in sales.items()
        if "Mumbai" in restaurant
        for dish in menu]
print(dishes)

#passing directly to another function
def display_dishes(dishes):
    print(dishes)

display_dishes([
    dish for restaurant, menu in sales.items()
    if "Mumbai" in restaurant
    for dish in menu.keys()
])