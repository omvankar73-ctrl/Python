"""#add&update
student={
    "name":"rahul",
    "marks":75
}
student["city"]="Ahmedabad"
print(student)

#check key exist
product={
    "name":"laptop",
    "price":75000,
    "rating":4.5
    }
key=input("Enter the key")
if key in product:
    print("key is present")
else:
    print("Not present")

#count word

words=["apple","mango","banana","apple","mango","banana"]
count={}
for word in words:
    if word in count:
        count[word]+=1
    else:
        count[word]=1
print(count)
#add two values of dictionaries

d={"a":10,"b":20,"c":45}
d2={"a":30,"b":10,"c":55}
ans=d.copy()
for key,value in d2.items():
    if key in ans:
        ans[key]+=value
    else:
        ans[key]=value
print(ans)

#highest value without max function
d={"a":10,"b":20,"c":45}
max=0
for key,value in d.items():
    if value>max:
        max=value
print(max)

#list to dictionary
l=[7,6,9]
l1=[32,24,78]
ans={}
for i in range(len(l)):
    ans[l[i]]=l1[i]
print(ans)
"""
#seprate even and odd values

numbers={"a":10,"b":21,"c":33,"d":40}
even={}
odd={}
for key,value in numbers.items():
    if value % 2==0:
        even[key]=value
    else:
        odd[key]=value
print("even:", even)
print("odd:",  odd)
