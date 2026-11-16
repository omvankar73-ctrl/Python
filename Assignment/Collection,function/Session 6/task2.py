"""Write a loop that takes two lists: usernames and their follower counts, and manually creates a dictionary 
(without using zip()) that maps each username to its follower count, similar to how Instagram tracks followers.
"""
usernames=["om","kashish","ved"]
follower_count=[500,600,100]
d={}
for i in range(len(usernames)):
    d[usernames[i]]=follower_count[i]
print(d)