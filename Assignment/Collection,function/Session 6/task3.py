"""Suppose you have two lists: one with IPL team names and another with their total points this season. 
Use zip() to combine them into a dictionary, then print only the teams that have more than 10 points.<br><br><em>
<strong>Hint:</strong> After creating the dictionary, use a for loop to filter and print.</em>"""

ipl_teams=["MI","CSK","GT","RCB"]
total_points=[21,2,20,75,49]
for team,point in zip(ipl_teams,total_points):
    if point>10:
        print(f"{team}.{point}")