#Write a program which accepts one number and rpints factorial of that number

num = int(input("Enter the num:"))

if num < 0 :
    print("Factorial of num:")
else:
    factorial=1
    for i in range(1,num+1):
        factorial=factorial *i
    print("Factorail of num:",factorial)

