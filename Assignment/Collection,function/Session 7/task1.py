"""Write a Python script that takes a string input from the user and prints a dictionary 
showing how many times each character appears in the string."""

n=input("Enter a string")
d={}
for ch in n:
    if ch in d:
        d[ch]+=1
    else:
        d[ch]=1
print(d)