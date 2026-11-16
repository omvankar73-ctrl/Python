"""Refactor your character count script to use a function named char_count_dict(text) that returns the
 frequency dictionary, and then print the dictionary sorted by character (A-Z or a-z)."""

def char_count_dict(text):
    d = {}
    for ch in text.lower():
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    return dict(sorted(d.items()))
text = input("Enter a string: ")
print(char_count_dict(text))