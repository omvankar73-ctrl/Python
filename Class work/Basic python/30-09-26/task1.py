#factorial  using recursion
"""def fac(n):
    if n == 0:
        return 1
    else:
        return n * fac(n - 1)
print(fac(5))  

#sum of n number using recursion
def sum(n):
    if n==1:
        return 1
    else:
        return n+sum(n-1)
print(sum(5))"""

"""#fibonnaci series using recursion
def fibo(n):
    if n==0:
        return 0
    if n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
print(fibo(10))
#to print series
n=10
for i in range(11):
    print(fibo(n-1)+fibo(n-2))"""

"""#prime number using recursion
def prime(n, i=2):
    if n < 2:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return prime(n, i + 1)
n = int(input("Enter a number: "))

if prime(n):
    print(n, "is a Prime Number")
else:
    print(n, "is not a Prime Number")"""

#print 1 to 10 using recursion
def print_num(n):
    if n == 0:
        return
    print_num(n - 1)
    print(n)

print_num(10)

#print n to 1
def print_num(n):
    if n == 0:
        return
    print(n)
    print_num(n - 1)

print_num(5)
