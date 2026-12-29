from functools import reduce


def Add(A,B):
    return A + B

def FindAddition(Numbers):
    result = None
    result = reduce(Add,Numbers)
    return result

def main():

    Value = [1,2,3,4,5]
    
    Ans = FindAddition(Value)
    print(Ans)
    
    Ans = FindAddition(Numbers = Value)
    print(Ans)
if __name__ == "__main__":
    main()