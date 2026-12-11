"""Requirements
- Set the secret number to 37.
- Use a while loop.
- Ask the user to guess a number.
- Print "Too high" if the guess is greater than the secret number.
- Print "Too low" if the guess is smaller.
- Count every attempt.
- Stop the loop when the guess is correct.
- Display the total attempts."""


secret_number=37
count=0
while True:
    n=int(input("Enter your number"))
    if n>secret_number:
        print("Too high")
    elif n<secret_number:
        print("too low")
    else:
        print("You win")
        break
    count+=1
print("Total attempt are: ",count)
