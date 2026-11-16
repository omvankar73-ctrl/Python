"""Given the following string: 'Virat scored 100, Rohit scored 80, and Gill scored 50 in the IPL match', write a function word_freq_dict(text) that returns a dictionary with the frequency of each word."""

def word_freq_dict(text):
    text = text.lower()
    text = text.replace(",", "")
    words = text.split()
    d = {}
    for word in words:
        if word in d:
            d[word] += 1
        else:
            d[word] = 1
    return d


text = "Virat scored 100, Rohit scored 80, and Gill scored 50 in the IPL match"

print(word_freq_dict(text))


