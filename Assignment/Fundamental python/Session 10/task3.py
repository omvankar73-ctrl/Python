"""Try to change the first element of your fav_apps tuple to 'YouTube' and observe the error message.
 Write a comment explaining why this happens based on tuple immutability."""

fav_apps = ('Instagram', 'Zomato', 'Spotify', 'WhatsApp', 'Flipkart')
fav_apps[0] = 'YouTube'
# Error occurs because tuples are immutable.
# Once a tuple is created, its elements cannot be changed.