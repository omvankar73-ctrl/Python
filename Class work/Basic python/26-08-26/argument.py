def prime(n,prime):
    for i in range(1,n+1):
        if n%i==0:
            prime+=1
    if prime==2:
        print("Number is prime")
    else:
        print("Not a prime")
n1=int(input("Enter number"))
prime(n1,0)
