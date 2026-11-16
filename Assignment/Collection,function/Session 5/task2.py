"""Build a nested dictionary called user_profiles where each key is a username (like 'raj_07', 'ananya_xo') 
and the value is another dictionary with keys: 'followers', 'following', and 'posts'. Add data for at least
 two users and print the number of followers for 'ananya_xo'"""

user_profiles = {
    "raj_07": {
        "followers": 1200,
        "following": 450,
        "posts": 35
    },
    "ananya_xo": {
        "followers": 2500,
        "following": 600,
        "posts": 48
    }
}
print("Ananya's followers:", user_profiles["ananya_xo"]["followers"])