#right triangle pattern
"""
for i in range(5):
    for j in range(i+1):
        print("*",end="")
    print()
#number pattern
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()

#same number printing

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()
"""
#left triangle
for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
    
