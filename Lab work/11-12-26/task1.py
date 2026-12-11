"""Next challenge — FizzBuzz
FizzBuzz is a classic beginner coding interview question.
Requirements
Print numbers from 1 to 100 using a loop.
- If a number is divisible by 3, print Fizz.
- If a number is divisible by 5, print Buzz.
- If a number is divisible by both 3 and 5, print FizzBuzz.
- Otherwise, print the number itself."""



#Print numbers from 1 to 100 using a loop.

for i  in range(1,101):
    print(i)

# FizzBuzz
n=int(input("Enter a number "))

if n%3==0 and n%5==0:
    print("FizzBuzz")
    if n%3==0:
        print("Fizz")
    elif n%5==0:
        print("Buzz")
    else:
        print(n)