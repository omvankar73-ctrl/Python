"""n=int(input("Enter how many elements you want in list:"))
l=[]
for i in range(1,n+1):
    value=input("Enter the value you want")
    l.append(value)
print(l)"""

#largest and smallest without max function

"""number=[1,3,4,2,5]
largest=number[0]
smallest=number[0]
for num in number:
    if num>largest:
        largest=num
    else:
        if num<smallest:
         smallest=num
print("largest number are",largest)
print("smallest number are",smallest)
"""

"""#even odd in list
l=[23,45,34,21,22]
for num in l:
    if num%2==0:
        print("Even number",num)
    else:
        print("Odd number",num)"""
"""#remove duplicate values
numbers=[1,2,3,4,1,2]
unique=[]
for num in numbers:
    if num  not in unique:
        unique.append(num)
print(unique)"""

#second largest number 

numbers=[45,78,23,89,67]
largest=numbers[0]
second_largest=numbers[0]
for num in numbers:
    if num> largest:
        second_largest=largest
    elif num>second_largest and num!=largest:
        second_largest=num
print("Largest:",largest)
print("second largest:",second_largest)

