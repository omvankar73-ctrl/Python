"""Use a lambda function with the filter() function to get only the usernames with more than 1000
 followers from this list: [('raj', 800), ('simran', 1500), ('veer', 1200), ('ananya', 950)].
   Print the usernames that would get the 'K' badge like Instagram."""

users = [('raj', 800), ('simran', 1500), ('veer', 1200), ('ananya', 950)]
k_badge_users = list(filter(lambda user: user[1] > 1000, users))
print([user[0] for user in k_badge_users])