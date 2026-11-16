"""def fibo():
    n=int(input("Enter Terms :"))
    n1=0
    n2=1
    
    print(n1)
    print(n2)
    for i in range(3,n+1):
     n3=n1+n2
     print(n3)
     n1=n2
     n2=n3
fibo()"""

#function without argument and without return value
"""def add():
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))
    c=a+b
    print("Addition is:",c)
add()"""

#function with argument and without return value
"""def add(a,b):
    c=a+b
    print("Addition is:",c)
c=int(input("Enter first number:"))
d=int(input("Enter second number:"))
add(c,d)"""

#function without argument and with return value
"""def add():
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))
    c=a+b
    return c
print("Addition is:",add())"""

#function with argument and with return value
def add(a,b):
 c=a+b
 return c

a=int(input("enter a 1st number"))
b=int(input("enter a 2nd number"))
print(add(a,b))
