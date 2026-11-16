import pymysql
mydb=pymysql.connect(host="localhost",user="root",password="")
mycursor=mydb.cursor()
mycursor.execute("CREATE DATABASE IF NOT EXISTS bank_managment_system ")
mydb.commit()

mydb=pymysql.connect(host="localhost",user="root",password="",database="bank_managment_system")
mycursor=mydb.cursor()
mycursor.execute("CREATE TABLE IF NOT EXISTS details (id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(200),mobile VARCHAR(15),password VARCHAR(200),balance DECIMAL(10,2))")
mydb.commit()
class Bank:
    def registration_ac(self):
        try:
            name=input("Enter your name")
            mobile=int(input("Enter mobile number"))
            password=input("Enter password")
            balance=5000
        except Exception as e:
            print(e)
        query="INSERT INTO details(name,mobile,password,balance) VALUES('%s','%s','%s','%s')"
        args=(name,mobile,password,balance)
        mycursor.execute(query%args)
        mydb.commit()
        print("Account created sucessfully")

    def login(self):
        try:
            name =input("Enter your name")
            password=int(input("Enter password"))
        except Exception as e:
            print(e)
            query="SELECT * FROM details WHERE name='%s' AND password='%s'"
            mycursor.execute(query % (name, password))
            account = mycursor.fetchone()
            if account:
                print("login sucessfull")
            else:
                print("Invalid name or password")

    def deposit(self):
        try:
            damount=int(input("Enter deposit amount"))
        except Exception as e:
            print(e)
            if damount>0:
                query="UPDATE details SET balance='%s'+balance"
                args=(damount)
                mycursor.execute(query%args)
                mydb.commit()
                print("Amount deposited sucessfully")

    def withdraw(self):
        try:
            wamount=int(input("Enter withdraw amount"))
        except Exception as e:
            print(e)
            if wamount>20000 :
                print("you canno")


  



