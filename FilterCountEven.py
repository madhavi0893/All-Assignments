def checkEven(No):
    result = None
    result = (No % 2 ==0)
    return result

def CountEven(Value):
    result = None
    EvenList = list(filter(checkEven,Value))
    result = len(EvenList)
    return result

def main():
    size = int(input("Enter number of elements:"))
    Numbers =[]

    print("Enter the numbers:")
    for i in range (size):
        Data = int(input())
        Numbers.append(Data)

    Ans = CountEven(Numbers)
    print("Count of even numbers:",Ans)

if __name__ == "__main__":
    main()