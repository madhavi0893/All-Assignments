def Square(No):
    return No ** 2


def FindSquares(Num):
    Result = None
    Result = list(map(Square,Num))
    return Result

def main():

    Value = [1,2,3,4,5]
    Ans = FindSquares(Value)
    print(Ans)
    Ans = FindSquares(Num=Value)
    print(Ans)

if __name__ == "__main__":
    main()
