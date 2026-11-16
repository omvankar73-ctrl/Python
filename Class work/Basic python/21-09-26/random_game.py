import random
"""l=[3455,56654,1425]
lucky=random.choice(l)
print(lucky)"""
lucky = random.randint(1,50)
print(lucky)
while True:
    print("**********Enter number between 1 to 50*********")
    choice=int(input("enter your choice"))
    if choice>50:
        print("Invalid number!!")
        break
    elif choice==lucky:
        print("Congrats!!!")
        break
    elif lucky>choice:
        print("Number is larger")
    else:
        print("Number is lesser")
