"""a=int(input("Enter a value of a"))
b=int(input("Enter a value of a"))
c=int(input("Enter a value of a"))
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")"""

"""a=int(input("Enter a value of a"))
b=int(input("Enter a value of b"))
c=int(input("Enter a value of c"))
if a>b:
    if a>c:
        print("a is greater")
    else:
        print("c is greater")
else:
    if b>c:
        print("b is greater")
    else:
        print("c is greater")"""

age=int(input("Enter your age: "))
weight=float(input("Enter your weight"))
if age>18:
    if weight>=55:
        print("You can donate blood")
    else:
        print("weight doesn't match with crietria")
else:
    if weight>=55:
        print("age is less")
