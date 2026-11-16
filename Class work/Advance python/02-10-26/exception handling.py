"""
try:
    n=int(input("Enter Number "))
    if(n==0):
        print("Zero")
    else:
        print("Not zero!!")
except ValueError as e:
    print(e)
else:
    print("try here")
finally:
    print("thankyou")"""


try:
    n=int(input("Enter Number "))
    if(n==0):
        print("Zero")
    else:
        print("Not zero!!")
except Exception as e:
    print(e)
    print("Invalid")

