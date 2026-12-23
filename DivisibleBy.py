#Write a programme to accept one number tha divisible by 3 and 5

num = int(input("Enter a number:"))

if (num % 3 ==0 and num % 5 ==0):
    print("Num is divisible by 3 and 5")
else:
    print("Num is not divisible 3 and 5")
    