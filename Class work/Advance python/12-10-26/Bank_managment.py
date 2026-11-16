class Bank:
    def ac_registration(self):
        name=input("Enter Name:")
        password=int(input("Enter password"))
        mobile=int(input("Enter mobile no:"))
        bal=5000
        ac_no=1234
        print("your account is open and initial balance is ",bal)
        print("Account no is",ac_no)
        self.bal=bal
        self.name=name
        self.password=password
    def deposit(self):
        damount=int(input("Enter deposit amount"))
        self.bal+=damount
        print("Deposit Sucessfully")
        print("you balance is",self.bal)
    def withdraw(self):
        wamount=int(input("Enter withdraw amount"))
        if wamount>20000:
            print("you cannot withdraw more than 20000")
        if self.bal==0:
            print("Not avaliable balance ")
        elif wamount>self.bal:
            print("your withdrwal amount is larger than balance")
            print("The difference is of ",wamount-self.bal)
        else:
            self.bal-=wamount
            print("withdraw sucessfully!!")
            print("your updated balance is ",self.bal)
    def checkbalance(self):
        print("your balance is ",self.bal)
obj=Bank()
menu="""
press 1 for account opening
press 2 for exit
"""
print(menu)
choice=int(input("Enter your choice"))
if choice==1:
    obj.ac_registration()
    while True:
        menu1="""
    press 1 for deposit
    press 2 foe withdraw
    press 3 for check balance
    press 4 for exit
    """
        print(menu1)
        choice1=int(input("Enter your choice"))
        if choice1==1:
            name=input("Enter your name")
            password=int(input("enter password"))
            if name==obj.name and password==obj.password:
                obj.deposit()
            else:
                print("Invalid name or password")
        elif choice1==2:
            name=input("Enter your name")
            password=int(input("enter password"))
            if name==obj.name and password==obj.password:
                    obj.withdraw()
            else:
                    print("Invalid name or password")
        elif choice1==3:
            name=input("Enter your name")
            password=int(input("enter password"))
            if name==obj.name and password==obj.password:
                        obj.checkbalance()
            else:
                        print("Invalid name or password")
        elif choice1==4:
            print("Thank uhh")
            break
        else:
            print("invalid choice")
            break
elif choice==2:
     print("thankyou!!")