#palindrome
"""s=input("Enter a string: ")
if s==s[::-1]:
    print("The string is a palindrome")
else:
    print("Not a string")"""

#find middle three letter of string

"""s=input("Enter a string")
if len(s)%2==0:
    print(s)
else:
    mid=len(s)//2
    print(s[mid-1]+s[mid]+s[mid+1])"""

"""#function with parameter
def middle(n):
    if len(s)%2==0:
        print(s)
    else:
        mid=len(s)//2
        print(s[mid-1]+s[mid]+s[mid+1])
s=input("enter a string")
middle(s)"""

#function with parameter with return
def middle(n):
    if len(s)%2==0:
        print(s)
    else:
        mid=len(s)//2
        return(s[mid-1]+s[mid]+s[mid+1])
s=input("enter a string")
result=middle(s)
print(result)

