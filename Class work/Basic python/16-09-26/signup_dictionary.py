import random

otp = random.randint(1000, 9999)
d = {}

while True:
    menu = """
    1. Sign Up
    2. Sign In
    3. Forget Password
    4. Exit
    """

    print(menu)

    choice = int(input("Enter your choice: "))

    # SIGN UP
    if choice == 1:
        name = input("Enter your username: ")
        email = input("Enter Email: ")
        mobile = input("Enter your mobile number: ")
        password = input("Enter your password: ")
        cpassword = input("Confirm your password: ")

        if password == cpassword:
            d['name'] = name
            d['email'] = email
            d['mobile'] = mobile
            d['password'] = password

            print("Sign Up Successful")
        else:
            print("Password and Confirm Password do not match")

    # SIGN IN
    elif choice == 2:
        email = input("Enter your email: ")
        password = input("Enter your password: ")

        if 'email' in d and 'password' in d:
            if d['email'] == email and d['password'] == password:
                print("Sign In Successful")
            else:
                print("Invalid email or password")
        else:
            print("Account not found! Please Sign Up first.")

    # FORGOT PASSWORD
    elif choice == 3:
        mobile = input("Enter your mobile number: ")

        if 'mobile' in d:
            if d['mobile'] == mobile:
                print("***** Your OTP is:", otp)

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
        else:
            print("Account not found! Please Sign Up first.")

    # EXIT
    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please enter 1 to 4.")