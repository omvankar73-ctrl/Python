"""class MyClass:
    def fun1(self,__a):
        print(__a)
    print("Hello method!1")
    def fun2(self):
        print("hello method 2!!")
    def fun3(self):
        print("Hello method 3!!")
obj=MyClass()
obj.fun1(10)
obj.fun2()
obj.fun3()"""

class Calc:
    def add(__a,__b):
        print("Addition is",__a+__b)
class Sum:
    def sum(__n,sum):
        for i in range(1,__n+1):
            sum+=i
        print("sum of n number is",sum)
class Even:
    def even(__n):
        if __n%2==0:
            print("even number")
        else:
            print("odd number")
class Fibo:
    def fibo(self,__n):
        __n1=0
        __n2=1
        for i in range(1,__n):
            __n3=__n1+__n2
            __n1=__n2
            __n2=__n3
            print("fibo series sum is",__n3)
c=Calc
__a=int(input("enter value of a"))
__b=int(input("enter value of a"))
c.add(__a,__b)
s=Sum
__n=int(input("Enter the number you want sum"))
s.sum(__n,0)
e=Even
__n=int(input("Enter the number you want check"))
e.even(__n)
f=Fibo()
__n=int(input("Enter the number you want till fibo sum"))
f.fibo(__n)





