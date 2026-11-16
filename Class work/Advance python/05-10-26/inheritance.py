#single inheritance
"""class MyClass:
    def fun1(self):
        print("Method1!")
class MyClass1(MyClass):
    def fun2(self):
     print("Method 2!")

obj=MyClass1()
obj.fun1()
obj.fun2()"""

# Multilevel Inheritance

class Even:
    def check(self, n):
        if n % 2 == 0:
            print("Number is even")
        else:
            print("Number is odd")


class Prime(Even):
    def checkss(self, n, prime=0):
        for i in range(1, n + 1):
            if n % i == 0:
                prime += 1

        if prime == 2:
            print("Number is prime")
        else:
            print("Number is not prime")
class Sum(Prime):
    def checks(self, n, total=0):
        for i in range(1, n + 1):
            total += i

        print("Sum is:", total)


obj = Sum()

while True:
    menu = """
    Press 1 for Even/Odd
    Press 2 for Prime
    Press 3 for Sum
    Press 4 for Exit
    """

    print(menu)

    try:
        n = int(input("Enter your choice: "))

        if n == 1:
            num = int(input("Enter a number: "))
            obj.check(num)

        elif n == 2:
            num = int(input("Enter a number: "))
            obj.checkss(num)

        elif n == 3:
            num = int(input("Enter a number: "))
            obj.checks(num)

        elif n == 4:
            print("Program exited")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")