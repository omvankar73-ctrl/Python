"""Modify your word frequency program to ignore common stopwords like 'the', 'and', 'in', 'of', 'a', 'to', '
is' when counting word frequencies.<br><br><em><strong>Constraint:</strong> Use a list of stopwords and filter
 them out before counting.</em>"""
def word_freq_dict(text):
    text = text.lower()
    text = text.replace(",", "")
    words = text.split()
    stopwords = ['the', 'and', 'in', 'of', 'a', 'to', 'is']
    d = {}
    for word in words:
        if word not in stopwords:
            if word in d:
                d[word] += 1
            else:
                d[word] = 1
    return d
text = "Virat scored 100, Rohit scored 80, and Gill scored 50 in the IPL match"
print(word_freq_dict(text))