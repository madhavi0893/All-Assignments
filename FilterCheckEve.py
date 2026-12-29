def CheckEven(No):
    return No % 2 ==0

def FindEven (Numbers):
    result = None
    result = list(filter(CheckEven,Numbers))
    return result

def main():
    Value = [1,2,3,4,5,6]
    Ans = FindEven(Value)
    print(Ans)
    Ans = FindEven(Numbers = Value)
    print(Ans)

if __name__ == "__main__":
    main()