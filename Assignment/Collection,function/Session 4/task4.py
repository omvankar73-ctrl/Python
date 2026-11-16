"""Create a mixed tuple called insta_post containing: post_id (int), username (string),
 likes (int), hashtags (list of strings), and is_public (boolean). Print the tuple and the type 
 of each element."""

insta_post = (
    101,
    "om_vankar",
    1250,
    ["#python", "#coding", "#developer"],
    True
)
print("Instagram Post:", insta_post)
for element in insta_post:
    print(element, "->", type(element))