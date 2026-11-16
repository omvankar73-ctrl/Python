n=int(input("Enter the number"))
rem=0
rev=0
n1=n
while n!=0:
  rem=n%10
  rev=rev*10+rem
  n//=10
print("reverse of number is ",rev)

if(n1==rev):
  print("number is palindrome")
else:
  print("not a palindrome")
