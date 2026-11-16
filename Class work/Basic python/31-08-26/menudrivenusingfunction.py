#withoutparameter and without return
def add():
    a=10
    b=13
    print(a+b)


#withoutparameter and with return
def rev():
    n=int(input("Enter number"))
    rev=0
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n=n//10
    return rev

#withparameter and without return

def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    print(fact)
    


#withparameter and withreturn
def sum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum
    

while True:
    menu="""
        press 1 for withoutparameter and without return
        press 2 for withoutparameter and with return
        press 3 for with parameter and without return
        press 4 for with parameter and with return
        press 5 for exit
    """
    print(menu)
    choice=int(input("Enter your choice"))
    if choice==1:
       add()
    elif choice==2:
        print("Reverse number is:", rev())
    elif choice==3:
        n1=int(input("Enter a number"))
        fact(n1)
    elif choice==4:
        n1=int(input("Enter a number"))
        result =sum(n1)
        print("Sum is",result)
    elif choice==5:
        print("Thank you!!")
        break
    else:
        print("Invalid choice")
        break

    






