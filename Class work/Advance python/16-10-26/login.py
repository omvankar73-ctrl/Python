from tkinter import *

def login():
    root=Tk()#constructor
    root.geometry("500x500")
    root.title("login form")

    email=Label(root,text="Enter Email",font=("Calbri",14,"bold"))
    email.place(x=50,y=100)

    root.mainloop()