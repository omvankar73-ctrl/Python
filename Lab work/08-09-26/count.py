s=input("Enter a string: ")
n=input("Enter a character you want to count")
count=0
for ch in s:
    if n==ch:
        count+=1
print("it repetated",count)