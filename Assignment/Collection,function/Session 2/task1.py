"""Create a Python list called playlist containing five of your favorite song names,
 then use a for loop to print each song with its position in the playlist (starting from 1)."""

playlist = ["Song 1", "Song 2", "Song 3", "Song 4", "Song 5"]
for i, song in enumerate(playlist, start=1):
    print(f"{i}. {song}")