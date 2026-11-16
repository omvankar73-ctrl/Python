s = input("Enter a string: ")
uppercount = 0
lowercount = 0
for ch in s:
    if ch.isupper():
        uppercount += 1
    else:
        lowercount += 1
print("Upper letters are:", uppercount)
print("Lower letters are:", lowercount)