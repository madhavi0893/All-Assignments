#write a program which accepta one number and prints sum of first N natural Numbers

def sumNatural(n):
    total=0
    i=1
    while i<=n:
        total = total+i
        i=i+1
    return total


def main():
    num=int(input("enter a number:"))
    result = sumNatural(num)

    print("Sum of first Natural num is:",result)

if __name__ =="__main__":
    main()
