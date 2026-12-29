from functools import reduce

def multiply(No1,No2):
    result = None
    result = No1 * No2
    return result

def ProdOfElements(Value):
    result = None
    result = reduce(multiply,Value)
    return result
def main():
    Size = int(input("Enter number of element:"))
    Numbers = []

    print("Enter the numbers:")
    for i in range(Size):
        Data = int(input())
        Numbers.append(Data)

    Ans = ProdOfElements(Numbers)
    print("product of all elements:",Ans)

if __name__ == "__main__":
    main()