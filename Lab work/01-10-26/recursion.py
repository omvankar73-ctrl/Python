"""#sum of n number
def sum(n):
    if n==1:
        return 1
    else:
        return n+sum(n-1)
n=int(input("Enter a number: "))
print("Sum of", n, "numbers is:", sum(n))

#print N to 1

def pri(n):
    if n==0:
        return 0
    else:
        print(n)
        return pri(n-1)

n=int(input("Enter a number"))
pri(n)

#print 1 to N
def number(n):
    if n==0:
        return 0
    else:
        number(n-1)
        print(n)
    
n=int(input("Enter nuber"))
number(n)


#count digit

def count_num(n):
    if n==0:
        return 0
    else:
     return 1+count_num(n//10)
print(count_num(12345))"""

#power of a number

def pow(n):
    if n==0:
        return 0
    else:
        return pow(n*n)
print(pow(5))

