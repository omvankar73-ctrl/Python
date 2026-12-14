"""a=int(input("Enter the value of a: "))#type casting
b=int(input("Enter the value of b: "))
print(a)
print(type(a))
print(b)
print(type(b))
print(f"sum of {a} and {b} is {a+b}")
print(f"subtraction of {a} and {b} is {a-b}")
print(f"multiplication of {a} and {b} is {a*b}")
print(f"division of {a} and {b} is {a/b}")"""

"""#reverse a string

n="hello"
reverse=""
#print(n[::-1])
for ch in n:
 reverse=ch+reverse
print(reverse)


l=[1,56,45,34,23,54]
for i in range(len(l)):
    for j in range(i+1,(len(l))):
        if l[i]>l[j]:
            l[i],l[j]=l[j],l[i]

print(l)
"""

l=[45,46,22,34,56]
largest=0
sl=0
for num in l:
    if num>largest:
        sl=largest
        largest=num
    elif num > sl and num != largest:
        sl = num
print(sl)