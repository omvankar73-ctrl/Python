"""Create a function called format_username that takes a username (positional argument)
 and an optional prefix (default value 'user_'). The function should return the username with the
   prefix added. Test the function with and without providing the prefix."""
def format_username(username, prefix='user_'):
    return prefix + username

# Test the function
print(format_username("john"))  # Output: user_john
print(format_username("jane", "admin_"))  # Output: admin_jane