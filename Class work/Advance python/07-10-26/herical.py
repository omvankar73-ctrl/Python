class A:
    def fun1():
        print("Method 1")
class B(A):
    def fun1():
        print("Method 2")
class C(A):
    def fun3():
        print("Method 3")
obj=B
oj=C
B.fun1()
C.fun3()
C.fun1()

