"""l=[3,4,56]#two list into dictionary
l1=[45,34,66]
d={}
for i in range(len(l)):
    d[l[i]]=l1[i]

print(d)"""

#square of key value
"""d={}

for i in range(1,31):
    d[i]=i*i
print(d)"""

#count alphabet in name

s=input("Enter name").lower()
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)

"""#add two value of dictionary value
d={'p':400,'q':100,'r':250}
d1={'p':200,'q':100}
ans={}
for i,j in d.items():
    for k,l in d1.items():
        if i == k:
            ans[i]=j+l
            break
        else:
            ans[i]=j
print(ans)"""


