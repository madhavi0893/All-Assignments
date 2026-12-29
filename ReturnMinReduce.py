from functools import reduce

def Max(A,B):
    if A > B:
        return A
    else:
        return B

def FindMax(Numbers):

    result = None
    result = reduce(Max,Numbers)
    return result

def main():

    Value = [10,45,53,89,12]

    Ans = FindMax(Value)
    print(Ans)
    Ans = FindMax(Numbers = Value)
    print(Ans)

if __name__ =="__main__":
    main()

