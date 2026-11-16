i = 1
evcount = 0
odcount = 0
evsum = 0
odsum = 0
total = 0

while(i <= 5):
    n = int(input("Enter the number: "))

    if(n % 2 == 0):
        print("even!")
        evsum += n
        evcount += 1
    else:
        print("odd")
        odsum += n
        odcount += 1

    total += n
    i += 1

print("Even number sum is", evsum)
print("Odd number sum is", odsum)
print("Total sum", total)
print("Total even numbers", evcount)
print("Total odd numbers", odcount)