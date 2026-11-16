class A:
    def fun1():
        print("Method 1!")
class B:
    def fun2():
        print("Method 2!")
class C(B,A):
    def fun3():
        print("Method 3!!")
obj=C
obj.fun1()
obj.fun2()
obj.fun3()