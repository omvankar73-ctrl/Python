"""Write a function display_friends() that takes a dictionary of Instagram usernames as keys and 
their follower counts as values, and prints each username with their followers in the format
: 'username: 2.3K followers'."""


def display_friends(friends_dict):
    for username, followers in friends_dict.items():
        if followers >= 1000:
            print(f"{username}: {followers/1000:.1f}K followers")
        else:
            print(f"{username}: {followers} followers")
friends = {
    "om": 2300,
    "rahul": 1500,
    "amit": 850
}
display_friends(friends)