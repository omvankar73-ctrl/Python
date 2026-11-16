"""Given three lists — movie titles, genres, and ratings — use zip() to create a list of dictionaries where each 
dictionary contains keys 'title', 'genre', and 'rating' for a movie, then print the list.<br><br><em><strong>
Constraint:</strong> Do not use any external libraries.</em>"""

titles = ["Pushpa", "KGF", "RRR"]
genres = ["Action", "Drama", "Adventure"]
ratings = [8.5, 9.0, 8.8]

movies = []

for title, genre, rating in zip(titles, genres, ratings):
    movies.append({
        "title": title,
        "genre": genre,
        "rating": rating
    })

print(movies)