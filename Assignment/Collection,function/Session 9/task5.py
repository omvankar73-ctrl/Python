"""Use ChatGPT to generate a lambda function that takes a string and returns True if it is a
 palindrome (reads the same forwards and backwards), otherwise False. Test it with 'madam', 
 'python', and 'noon'."""
is_palindrome = lambda s: s == s[::-1]
print(is_palindrome('madam'))  # True
print(is_palindrome('python'))  # False
print(is_palindrome('noon'))  # True