import random
l=["Rock","paper","sicssor"]
computer=random.choice(l)
while True:
    print("*****choose from rock,paper and sicssor if you want to exit press 4")
    choice=input("Enter your choice")
    print(computer)
    if choice==computer:
        print("draw")
    elif choice=="rock" and computer=="paper":
        print("you lose")
    elif choice=="paper" and computer=="sicssor":
        print("you lose")
    elif choice=="sicssor" and computer=="rock":
        print("you lose")
    elif choice==4:
        break
    else:
        print("you win")
