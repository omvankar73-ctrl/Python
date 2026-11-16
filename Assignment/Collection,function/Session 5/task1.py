"""Create a Python dictionary called playlist with three songs as keys and their durations (in seconds) as values.
 Update the duration of one song and print the updated dictionary."""

playlist = {
    "Perfect": 4,
    "Shape of You": 3,
    "Starboy": 5
}
playlist.update({"Starboy": 5.6})
print(playlist)