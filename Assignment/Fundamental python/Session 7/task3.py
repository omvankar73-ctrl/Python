"""Write a Python for loop that checks a list of playlists:
 ['Chill Vibes', 'Workout', 'Focus', 'Party'], and 
 uses the pass statement when the playlist is 'Focus', but prints all other playlist names."""

playlist= ['Chill Vibes', 'Workout', 'Focus', 'Party']
for play in playlist:
    if play=='Focus':
        pass
    print(play)