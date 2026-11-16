n=int(input("Enter the value of n: "))
rev=0
rem=n%10
rev=rev+(rem*rem*rem)
n=n/10
print(rev)