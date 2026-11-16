c=int(input("Enter the temprature in celsius:"))
if c>=50:
    print("Invalid temp")
elif c>=40 and c<50:
    print("too hot")
elif c>=30 and c<40:
    print("hot")
elif c>=20 and c<30:
    print("Normal")
elif c>=10 and c<20:
    print("cold")
elif c>=0 and c<10:
    print("to cold")
else:
    print("freeze")