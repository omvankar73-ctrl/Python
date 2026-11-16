"""Create a program that reads a short review (multi-line string) about your favorite food delivery app 
(like Zomato or Swiggy) and counts the frequency of each word, displaying the results as a dictionary.
<br><br><em><strong>Hint:</strong> Convert all words to lowercase and remove punctuation for accurate counting.</em>"""

review = """Zomato is a good food delivery app.
Zomato delivers food fast.
Food quality is good."""
review = review.lower()
for ch in ".,!?":
    review = review.replace(ch, "")
words = review.split()
d = {}
for word in words:
    if word in d:
        d[word] += 1
    else:
        d[word] = 1

print(d)