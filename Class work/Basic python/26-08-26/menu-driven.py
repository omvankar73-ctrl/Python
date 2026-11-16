while True:
    menu="""
    press 1 for fibonacci series
    press 2 for prime number 
    press 3 for reverse number
    press 4 for exit
"""
    print(menu)
    choice=int(input("Enter your choice:"))

    if choice==1:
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
    elif choice==2:
       prime=0
       n=int(input("Enter number"))
       for i in range(1,n+1):
          if(n%i==0):
             prime+=1

       if prime==2:
        print ("number is prime")
       else:
          print("Not a prime")
    elif choice==3:
       rev=0
       rem=0
       n=int(input("Enter number"))
       temp=n
       while n!=0:
          rem=n%10
          rev=rev*10+rem
          n=n//10

       print(rev)
    elif choice==4:
       print("Thank uhh!")
       break
    else:
       print("Invalid choice")
       break
        

