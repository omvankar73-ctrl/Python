from tkinter import *
from login import login
root=Tk()#constructor

root.geometry("500x500")#GUI screen ratio
root.title("registration form!!")

name=Label(root,text="Enter Name",font=("Calbri",14,"bold"))
name.place(x=50,y=50)

email=Label(root,text="Enter email",font=("Calbri",14,"bold"))
email.place(x=50,y=100)

mobile=Label(root,text="Enter mobile number",font=("Calbri",14,"bold"))
mobile.place(x=50,y=150)

password=Label(root,text="ENter password",font=("Calbri",14,"bold"))
mobile.place(x=50,y=200)

cpassword=Label(root,text="Enter cpassword",font=("Calbri",14,"bold"))
cpassword.place(x=50,y=250)

ename=Entry(root,bg="yellow")
ename.place(x=280,y=60)

eemail=Entry(root,bg="yellow")
eemail.place(x=280,y=110)

emobile=Entry(root,bg="yellow")
emobile.place(x=280,y=160)

epassword=Entry(root,bg="yellow")
epassword.place(x=280,y=210)

ecpassword=Entry(root,bg="yellow")
ecpassword.place(x=280,y=270)

insert=Button(root,fg="red",font=("Calbri",18,"italic"),text="Insert",command=login)
insert.place(x=50,y=340)

update=Button(root,fg="red",font=("Calbri",18,"italic"),text="update")
update.place(x=140,y=340)

delete=Button(root,fg="red",font=("Calbri",18,"italic"),text="delete")
delete.place(x=250,y=340)

search=Button(root,fg="red",font=("Calbri",18,"italic"),text="search")
search.place(x=350,y=340)

root.mainloop()
