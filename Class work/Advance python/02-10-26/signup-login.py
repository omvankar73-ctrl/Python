import random
otp=random.randint(1000,9999)
d={}
while True:
        menu="""
        1.Sign up
        2.Sign in
        3. change password"""
        print(menu)
        try:
            n=int(input("Enter your choice"))
        except Exception as e:
             print("Something went wrong",e)
             continue
        if n==1:
             try:
                 name=input("Enter your username")
                 email=input("enter Email:")
                 mobile=input("Enter your mobile number: ")
                 password=input("Enter your password: ")
                 cpassword=input("Confirm your password: ")
                 if password==cpassword:
                  d['email']=email
                  d['mobile']=mobile
                  d['password']=password
                  print("Sign Up Successful")
                 else:
                    print("Password and Confirm Password do not match")
             except Exception as e:
                  print("Something went wrong",e)
        elif n==2:
            try:
                email=input("Enter user name")
                password=input("Enter your password: ")
                if d['email']==email and d['password']==password:
                 print("Sign In Successful")
                else:
                    print("Invalid username or password")
            except Exception as e:
                print("Something went wrong",e)
        elif n==3:
            try:
                mobile=input("Enter mobile number")
                if d['mobile']==mobile:
                    print("your otp is",otp)
                    uotp = int(input("Enter your OTP: "))
                    if uotp == otp:
                        password = input("Enter your new password: ")
                        cpassword = input("Confirm new password: ")
                    
                        if password == cpassword:
                            d['password'] = password
                            print("Password changed successfully")
                        else:
                            print("Password and Confirm Password do not match")
                    
                    else:
                        print("Invalid OTP")
                    
                else:
                        print("Mobile number not found")
            except Exception as e:
                print("Something went wrong ",e)
        elif n == 4:
                print("Thank you!")
                break
        
        else:
                print("Invalid choice! Please enter 1 to 4.")
                    
        