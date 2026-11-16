evensum=0
oddsum=0
total=0
for i in range(1,6,1):
    n=int(input("Enter the number"))
    if n%2==0 :
        print("even")
        evensum+=n

    else:
        print("odd")
        oddsum+=n

    total+=n
print("Sum of even number is",evensum)
print("Sum of odd number is",oddsum)
print("Total of sum of number is",total)