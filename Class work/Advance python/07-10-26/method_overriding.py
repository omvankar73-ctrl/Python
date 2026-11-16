class A:
    def fun1(self):
        print("Method1!!")
class B:
    def fun1(self):
        super().fun1()
        print("Method 2!!")
class C(B,A):#use super() according to flow 
    def fun1(self):
        super().fun1()
        print("Method 3!!")
obj=C()
obj.fun1()
