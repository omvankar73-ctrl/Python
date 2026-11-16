class Employee:
    def __init__(self,a,b):
        print("initial method")
        self.a=a
        self.b=b
    def __str__(self):
        return f"{self.a},{self.b}"
    def __add__(self, obj):
       x= self.a+obj.a
       y= self.b+obj.b
       return(x,y)
    def __sub__(self, obj):
        x= self.a-obj.a
        y= self.b-obj.b
        return(x,y)
    def __mul__(self, obj1):
        z= self.a*obj1.a
        w= self.b*obj1.b
        return(z,w)
        
obj=Employee(20,30)
obj1=Employee(14,25)
print("Addition ",obj+obj1)
print("Subtraction ",obj-obj1)
print("multiplication ",obj*obj1)