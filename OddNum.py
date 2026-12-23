#Write a programme which accepts one number and prints all odd number till that number


num=int(input("Enter num:"))
for i in range(1,num+1):
    if i % 2 !=0:
        print(i)
